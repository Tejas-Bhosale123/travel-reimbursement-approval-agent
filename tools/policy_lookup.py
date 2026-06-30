import os
from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings


class PolicyLookupTool:
    def __init__(
        self,
        policy_file="data/policy.txt",
        persist_directory="policy_db",
    ):
        self.policy_file = policy_file
        self.persist_directory = persist_directory

        embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        if not os.path.exists(self.persist_directory):

            loader = TextLoader(policy_file)
            docs = loader.load()

            splitter = RecursiveCharacterTextSplitter(
                chunk_size=500,
                chunk_overlap=100,
            )

            splits = splitter.split_documents(docs)

            vectordb = Chroma.from_documents(
                splits,
                embeddings,
                persist_directory=self.persist_directory,
            )

            vectordb.persist()

        self.db = Chroma(
            persist_directory=self.persist_directory,
            embedding_function=embeddings,
        )

    def lookup(self, query: str):

        docs = self.db.similarity_search(query, k=2)

        return "\n\n".join([doc.page_content for doc in docs])