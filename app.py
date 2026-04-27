import streamlit as st
import os
from dotenv import load_dotenv
from PyPDF2 import PdfReader

# LangChain (updated modular imports)
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings, ChatOpenAI

# -------------------------------
# Load API Key (local + cloud)
# -------------------------------
load_dotenv()

api_key_input = st.sidebar.text_input("Enter OpenAI API Key", type="password")

api_key = api_key_input if api_key_input else os.getenv("OPENAI_API_KEY")

#  STOP if key is missing
if not api_key:
    st.warning("⚠️ Please enter your OpenAI API key in the sidebar or .env file")
    st.stop()

#  Only set if valid
os.environ["OPENAI_API_KEY"] = str(api_key)
# -------------------------------
# App Title
# -------------------------------
st.title(" Legal Document Review App")

# -------------------------------
# Upload PDF
# -------------------------------
uploaded_file = st.file_uploader("Upload a PDF file", type="pdf")

# -------------------------------
# Extract Text from PDF
# -------------------------------
def extract_text(pdf):
    text = ""
    reader = PdfReader(pdf)
    for page in reader.pages:
        content = page.extract_text()
        if content:
            text += content
    return text

# -------------------------------
# Process PDF
# -------------------------------
if uploaded_file is not None:
    with st.spinner("Reading PDF..."):
        raw_text = extract_text(uploaded_file)

    if not raw_text:
        st.error("❌ Could not extract text. Please upload a text-based PDF.")
        st.stop()

    st.subheader("📖 Preview")
    st.text_area("Extracted Text", raw_text[:2000], height=200)

    # Split text into chunks
    text_splitter = CharacterTextSplitter(
        separator="\n",
        chunk_size=1000,
        chunk_overlap=200
    )
    texts = text_splitter.split_text(raw_text)

    # Create embeddings + vector store
    with st.spinner("Creating embeddings..."):
        embeddings = OpenAIEmbeddings()
        vectorstore = FAISS.from_texts(texts, embeddings)

    # Save to session
    st.session_state.vectorstore = vectorstore

    st.success("✅ Document processed successfully!")

# -------------------------------
# Question Answering
# -------------------------------
if "vectorstore" in st.session_state:
    st.subheader("❓ Ask Questions")

    query = st.text_input("Ask something about the document")

    if query:
        retriever = st.session_state.vectorstore.as_retriever()
        docs = retriever.get_relevant_documents(query)

        llm = ChatOpenAI(model="gpt-4", temperature=0)

        # Combine retrieved text
        context = "\n\n".join([doc.page_content for doc in docs])

        prompt = f"""
You are a legal assistant. Answer the question based only on the context below.

Context:
{context}

Question:
{query}
"""

        with st.spinner("Thinking..."):
            response = llm.invoke(prompt)

        st.write("### 🧠 Answer:")
        st.write(response.content)

# -------------------------------
# Summarization
# -------------------------------
if "vectorstore" in st.session_state:
    if st.button("📌 Generate Summary"):
        retriever = st.session_state.vectorstore.as_retriever()
        docs = retriever.get_relevant_documents("Summarize the document")

        llm = ChatOpenAI(model="gpt-4", temperature=0)

        context = "\n\n".join([doc.page_content for doc in docs])

        prompt = f"""
Provide a clear and structured summary of the following legal document:

{context}
"""

        with st.spinner("Generating summary..."):
            response = llm.invoke(prompt)

        st.write("### 📄 Summary:")
        st.write(response.content)