import chromadb

# ✅ Local ChromaDB client (no cloud needed)
client = chromadb.Client()

# Create or load collection
collection = client.get_or_create_collection(
    name="health_collection"
)
