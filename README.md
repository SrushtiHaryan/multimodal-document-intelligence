# 🚀 Multimodal Document Intelligence Platform

AI-powered document analysis platform that processes PDFs, presentations, and spreadsheets with multimodal understanding (text + vision).

## ✨ Features

- 📄 Multi-format support (PDF, DOCX, PPTX, XLSX)
- 🤖 Natural language Q&A over documents
- 📊 Table extraction and analysis
- 🖼️ Chart and diagram interpretation
- 🔍 Multi-document comparison
- 📤 Structured data export (JSON, CSV)

## 🏗️ Architecture

- **Backend**: FastAPI + LangChain
- **LLM**: Llama 3.1 (via Ollama)
- **Vision**: Llava 1.6
- **Vector DB**: ChromaDB
- **Frontend**: Streamlit

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- Ollama installed ([installation guide](https://ollama.ai))

### Installation

1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/multimodal-document-intelligence.git
cd multimodal-document-intelligence
```

2. Install Ollama models
```bash
ollama pull llama3.1:8b
ollama pull llava:latest
```

3. Set up backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cp ../.env.example ../.env
```

4. Set up frontend
```bash
cd ../frontend
pip install -r requirements.txt
```

5. Run the application
```bash
# Terminal 1: Backend
cd backend
uvicorn app.main:app --reload

# Terminal 2: Frontend
cd frontend
streamlit run app.py
```

## 📚 Documentation

- [Architecture](docs/architecture.md)
- [API Documentation](docs/api.md)
- [Setup Guide](docs/setup.md)

## 🗺️ Roadmap

- [x] Basic PDF text extraction
- [x] Q&A with RAG
- [ ] Table extraction
- [ ] Vision-based chart interpretation
- [ ] Multi-document comparison
- [ ] React frontend
- [ ] Docker deployment

## 📝 License

MIT License - see [LICENSE](LICENSE)

## 🤝 Contributing

Contributions welcome! Please open an issue first to discuss changes.

---

Built with ❤️ for AI Engineering