import streamlit as st
import requests
import json

# Configuration
API_URL = "http://localhost:8000/api"

st.set_page_config(
    page_title="Document Intelligence",
    page_icon="📄",
    layout="wide"
)

st.title("🚀 Multimodal Document Intelligence")
st.markdown("Upload documents and extract content using AI")

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    st.info(f"**API:** {API_URL}")
    
    # Check API health
    try:
        response = requests.get(f"{API_URL}/health", timeout=2)
        if response.status_code == 200:
            st.success("✅ Backend Connected")
        else:
            st.error("❌ Backend Error")
    except:
        st.error("❌ Backend Offline")
    
    st.divider()
    st.caption("Week 1: Text Extraction")

# Main content
st.subheader("📤 Upload Document")

uploaded_file = st.file_uploader(
    "Choose a file",
    type=["pdf", "docx", "pptx", "txt"],
    help="Supported formats: PDF, DOCX, PPTX, TXT"
)

if uploaded_file:
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.info(f"📄 **File:** {uploaded_file.name}")
    
    with col2:
        process_button = st.button("🔍 Process", type="primary", use_container_width=True)
    
    if process_button:
        with st.spinner("Processing document..."):
            try:
                # Send file to API
                files = {"file": (uploaded_file.name, uploaded_file.getvalue())}
                response = requests.post(f"{API_URL}/upload", files=files)
                
                if response.status_code == 200:
                    result = response.json()
                    
                    # Display metadata
                    st.success("✅ Document processed successfully!")
                    
                    st.subheader("📊 Document Metadata")
                    metadata = result.get('metadata', {})
                    
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Format", metadata.get('format', 'N/A').upper())
                    with col2:
                        if 'page_count' in metadata:
                            st.metric("Pages", metadata['page_count'])
                        elif 'slide_count' in metadata:
                            st.metric("Slides", metadata['slide_count'])
                        elif 'paragraph_count' in metadata:
                            st.metric("Paragraphs", metadata['paragraph_count'])
                    with col3:
                        file_size = result['file_info']['size_bytes']
                        st.metric("Size", f"{file_size / 1024:.1f} KB")
                    
                    # Display extracted text
                    st.subheader("📝 Extracted Text")
                    full_text = result.get('full_text', '')
                    
                    if full_text:
                        # Show preview
                        with st.expander("📖 View Full Text", expanded=True):
                            st.text_area(
                                "Content",
                                full_text,
                                height=400,
                                label_visibility="collapsed"
                            )
                        
                        # Stats
                        char_count = len(full_text)
                        word_count = len(full_text.split())
                        
                        col1, col2 = st.columns(2)
                        with col1:
                            st.metric("Characters", f"{char_count:,}")
                        with col2:
                            st.metric("Words", f"{word_count:,}")
                        
                        # Store in session state for later Q&A
                        st.session_state['document_text'] = full_text
                        st.session_state['document_metadata'] = metadata
                        st.session_state['file_name'] = uploaded_file.name
                        
                    else:
                        st.warning("⚠️ No text extracted from document")
                        
                else:
                    st.error(f"❌ Error: {response.text}")
                    
            except Exception as e:
                st.error(f"❌ Error processing document: {str(e)}")

# Q&A Section (placeholder for tomorrow)
st.divider()
st.subheader("💬 Ask Questions")

if 'document_text' in st.session_state:
    st.info(f"📄 Document loaded: **{st.session_state.get('file_name')}**")
    
    query = st.text_input("Ask a question about your document", placeholder="e.g., What is the main topic?")
    
    if query:
        st.info("🚧 Q&A functionality coming in Day 2!")
        st.markdown("**Your question:** " + query)
else:
    st.info("👆 Upload and process a document first to enable Q&A")

# Footer
st.divider()
st.caption("Built with FastAPI + Streamlit")