from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

# Read regulations file
with open("data/regulations.txt", "r") as file:
    text = file.read()

# Split text
splitter = CharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=20
)

docs = splitter.create_documents([text])

# Embedding model
embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Create vector DB
db = Chroma.from_documents(
    docs,
    embedding=embedding,
    persist_directory="chroma_db"
)

print("Vector database created successfully")