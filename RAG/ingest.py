import os

from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

# -----------------------------
# Configuration
# -----------------------------
POLICY_PATH = "data/policy.txt"
VECTOR_DB_PATH = "vector_db"

# -----------------------------
# Load Policy
# -----------------------------
loader = TextLoader(POLICY_PATH, encoding="utf-8")
documents = loader.load()

# -----------------------------
# Split Documents
# -----------------------------
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=400,
    chunk_overlap=50
)

docs = text_splitter.split_documents(documents)

# -----------------------------
# Embedding Model
# -----------------------------
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# -----------------------------
# Create Vector Store
# -----------------------------
vectorstore = Chroma.from_documents(
    documents=docs,
    embedding=embedding_model,
    persist_directory=VECTOR_DB_PATH
)

print("=" * 50)
print("Policy successfully indexed!")
print(f"Total Chunks : {len(docs)}")
print(f"Vector DB Saved At : {VECTOR_DB_PATH}")
print("=" * 50)