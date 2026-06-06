from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

# Load embedding model
embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Load vector database
db = Chroma(
    persist_directory="chroma_db",
    embedding_function=embedding
)

# Researcher Agent
def researcher_agent(query):

    results = db.similarity_search(query, k=2)

    return [doc.page_content for doc in results]