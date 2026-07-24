"""
API routes for document processing
"""
from fastapi import APIRouter, UploadFile, File, HTTPException
from pathlib import Path
import shutil
import uuid
from typing import Dict

from app.services.document_processor import DocumentProcessor

router = APIRouter()
processor = DocumentProcessor()

# Directory to store uploaded files
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)) -> Dict:
    """
    Upload and process a document
    
    Args:
        file: Uploaded file (PDF, DOCX, PPTX, TXT)
        
    Returns:
        Processed document content and metadata
    """
    # Validate file type
    allowed_extensions = {'.pdf', '.docx', '.pptx', '.txt'}
    file_extension = Path(file.filename).suffix.lower()
    
    if file_extension not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type. Allowed: {', '.join(allowed_extensions)}"
        )
    
    # Generate unique filename
    file_id = str(uuid.uuid4())
    file_path = UPLOAD_DIR / f"{file_id}{file_extension}"
    
    try:
        # Save uploaded file
        with file_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Process document
        result = processor.process_document(str(file_path))
        
        if not result.get('success'):
            raise HTTPException(status_code=500, detail=result.get('error'))
        
        # Add file info to result
        result['file_info'] = {
'filename': file.filename,
            'file_id': file_id,
            'size_bytes': file_path.stat().st_size
        }
        
        return result
        
    except Exception as e:
        # Clean up file if processing failed
        if file_path.exists():
            file_path.unlink()
        raise HTTPException(status_code=500, detail="Internal Server Error")
    
    finally:
        file.file.close()


@router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "document-processor"}