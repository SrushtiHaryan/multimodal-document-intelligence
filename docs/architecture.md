# Architecture Overview

## System Components

### 1. Document Processing Pipeline
- **Input**: PDF, DOCX, PPTX files
- **Processing**: Text extraction, table detection, image extraction
- **Output**: Structured document representation

### 2. Multimodal Understanding
- **Text Branch**: Llama 3.1 for text understanding
- **Vision Branch**: Llava for images, charts, diagrams
- **Fusion**: Combine text + vision insights

### 3. RAG System
- **Chunking**: Semantic chunking with overlap
- **Embeddings**: sentence-transformers
- **Retrieval**: Hybrid dense + sparse search
- **Generation**: Context-aware Q&A

### 4. API Layer
- REST endpoints for upload, query, export
- WebSocket for real-time processing updates
- Authentication (planned)

## Tech Stack Details

[Detailed component descriptions...]