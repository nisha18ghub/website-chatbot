## Website-Based Chatbot

### Overview
AI chatbot that answers questions strictly from website content.

### Architecture
- Web crawler (BeautifulSoup)
- Text chunking (LangChain)
- Embeddings (SentenceTransformers)
- Vector DB (FAISS)
- LLM (DistilBERT)
- UI (Streamlit)

### Why FAISS?
Lightweight, fast, local persistence.

### LLM(QA Model)
DistilBERT (Extractive Question Answering)

### How to Run
pip install -r requirements.txt
streamlit run app.py
