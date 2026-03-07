"""
Document processing service for extracting text from various formats
"""
import pymupdf  # PyMuPDF
from pathlib import Path
from typing import Dict, List
import logging

logger = logging.getLogger(__name__)

class DocumentProcessor:

    def __init__(self):
        self.supported_formats = ['.pdf', '.docx', '.pptx', '.txt']

    
    def process_document(self, file_path: str) -> Dict:

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"FIle not found: {file_path}")

        extension = path.suffix.lower()

        if extension == '.pdf':
            return self.process_pdf(file_path)
        elif extension == '.docx':
            return self.process_docx(file_path)
        elif extension == '.pptx':
            return self.process_pptx(file_path)
        elif extension == '.txt':
            return self.process_txt(file_path)
        else:
            raise ValueError(f"Unsupported file format: {extension}")

    
    def process_pdf(self, file_path: str) -> Dict:

        try:
            doc = pymupdf.open(file_path)

            metadata = {
                'page_count': len(doc),
                'title': doc.metadata.get('title', ''),
                'author': doc.metadata.get('author', ''),
                'format': 'pdf'
            }

            pages = []
            full_text = []

            for page_num, page in enumerate(doc, start=1):
                text = page.get_text()
                pages.append({
                    'page_number': page_num,
                    'text': text,
                    'char_count': len(text)
                })
                full_text.append(text)
            
            doc.close()
            
            return {
                'metadata': metadata,
                'pages': pages,
                'full_text': '\n\n'.join(full_text),
                'success': True
            }
        
        except Exception as e:
            logger.error(f"Error processing PDF: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }

    def _process_docx(self, file_path: str) -> Dict:
        """Extract text from DOCX"""
        try:
            from docx import Document
            
            doc = Document(file_path)
            
            paragraphs = [para.text for para in doc.paragraphs if para.text.strip()]
            full_text = '\n\n'.join(paragraphs)
            
            metadata = {
                'paragraph_count': len(paragraphs),
                'format': 'docx'
            }
            
            return {
                'metadata': metadata,
                'full_text': full_text,
                'paragraphs': paragraphs,
                'success': True
            }
            
        except Exception as e:
            logger.error(f"Error processing DOCX: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def _process_pptx(self, file_path: str) -> Dict:
        """Extract text from PPTX"""
        try:
            from pptx import Presentation
            
            prs = Presentation(file_path)
            
            slides = []
            full_text = []
            
            for slide_num, slide in enumerate(prs.slides, start=1):
                slide_text = []
                
                for shape in slide.shapes:
                    if hasattr(shape, "text"):
                        slide_text.append(shape.text)
                
                slide_content = '\n'.join(slide_text)
                slides.append({
                    'slide_number': slide_num,
                    'text': slide_content
                })
                full_text.append(slide_content)
            
            metadata = {
                'slide_count': len(prs.slides),
                'format': 'pptx'
            }
            
            return {
                'metadata': metadata,
                'slides': slides,
                'full_text': '\n\n'.join(full_text),
                'success': True
            }
            
        except Exception as e:
            logger.error(f"Error processing PPTX: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def _process_txt(self, file_path: str) -> Dict:
        """Extract text from TXT file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                text = f.read()
            
            return {
                'metadata': {'format': 'txt'},
                'full_text': text,
                'success': True
            }
            
        except Exception as e:
            logger.error(f"Error processing TXT: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }

            



