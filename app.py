import streamlit as st
import tempfile
import PyPDF2
import re
from collections import Counter

st.set_page_config(page_title="Document Analysis", page_icon="📋")
st.title("📋 Document Analysis with LLM Patterns")
st.markdown("Extract text, analyze structure, and build Q&A from PDFs.")

with st.sidebar:
    st.header("📋 Analysis Pipeline")
    st.markdown("""
    1. Text extraction
    2. Structure analysis
    3. Key entity extraction
    4. Summarization
    5. Q&A preparation
    """)

uploaded_file = st.file_uploader("Upload a PDF:", type="pdf")

if uploaded_file:
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        tmp.write(uploaded_file.read())
        tmp_path = tmp.name
    
    pdf_reader = PyPDF2.PdfReader(tmp_path)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()
    
    st.success(f"✅ Extracted {len(text)} characters")
    
    # Analysis tabs
    tab1, tab2, tab3, tab4 = st.tabs(["📊 Structure", "🔑 Entities", "📝 Summary", "❓ Q&A"])
    
    with tab1:
        st.subheader("Document Structure")
        sentences = [s.strip() for s in re.split(r'[.!?]+', text) if s.strip()]
        paragraphs = [p.strip() for p in text.split('\n\n') if p.strip()]
        
        col1, col2, col3 = st.columns(3)
        with col1: st.metric("Characters", len(text))
        with col2: st.metric("Sentences", len(sentences))
        with col3: st.metric("Paragraphs", len(paragraphs))
    
    with tab2:
        st.subheader("Key Entities")
        capitalized = re.findall(r'\b[A-Z][a-z]+(?:\s[A-Z][a-z]+)*\b', text)
        top_entities = Counter(capitalized).most_common(15)
        
        for entity, count in top_entities:
            st.markdown(f"- **{entity}** ({count} times)")
    
    with tab3:
        st.subheader("Auto-Summary")
        paragraphs = [p.strip() for p in text.split('\n\n') if len(p.strip()) > 100]
        st.markdown("**First 3 paragraphs:**")
        for p in paragraphs[:3]:
            st.markdown(f"> {p[:500]}")
    
    with tab4:
        st.subheader("Suggested Questions")
        entities = re.findall(r'\b[A-Z][a-z]+(?:\s[A-Z][a-z]+)*\b', text)
        top = [e for e, _ in Counter(entities).most_common(5)]
        
        st.markdown("Try asking:")
        for entity in top:
            st.markdown(f"- What is **{entity}**?")
            st.markdown(f"- How does **{entity}** work?")