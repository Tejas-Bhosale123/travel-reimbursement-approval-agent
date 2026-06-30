from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

VECTOR_DB_PATH = "vector_db"

# -----------------------------
# Load Embedding Model
# -----------------------------
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# -----------------------------
# Load Vector Database
# -----------------------------
vectorstore = Chroma(
    persist_directory=VECTOR_DB_PATH,
    embedding_function=embedding_model
)

retriever = vectorstore.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 3}
)

# -----------------------------
# Retrieve Relevant Policy
# -----------------------------
def retrieve_policy(query: str) -> str:
    """
    Returns relevant policy text based on the claim.
    """

    docs = retriever.invoke(query)

    if not docs:
        return "No relevant policy found."

    policy_text = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    return policy_text


# -----------------------------
# Testing
# -----------------------------
if __name__ == "__main__":

    query = "Hotel reimbursement above 6000"

    result = retrieve_policy(query)

    print("=" * 50)
    print("Relevant Policy")
    print("=" * 50)
    print(result)
    