
import chromadb
from sentence_transformers import SentenceTransformer
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DB_PATH = BASE_DIR / "chroma_db"

MODEL_NAME = (
    "sentence-transformers/"
    "paraphrase-multilingual-MiniLM-L12-v2"
)

# Verify database exists
if not (DB_PATH / "chroma.sqlite3").exists():
    raise FileNotFoundError("ChromaDB database not found")

# Load embedding model
print("Loading embedding model...")

model = SentenceTransformer(
    MODEL_NAME,
    device="cpu"
)

# Connect to existing ChromaDB
client = chromadb.PersistentClient(
    path=str(DB_PATH)
)

collection = client.get_collection(
    name="cwh_backend_lectures",
    embedding_function=None
)

print("Total records:", collection.count())

assert collection.count() == 2594


def search_lectures(query, top_k=5):

    # Generate question embedding
    query_embedding = model.encode(
        query,
        normalize_embeddings=True
    ).tolist()

    # Search vector database
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k,
        include=[
            "documents",
            "metadatas",
            "distances"
        ]
    )

    retrieved_chunks = []

    for i in range(len(results["ids"][0])):

        metadata = results["metadatas"][0][i]

        retrieved_chunks.append({
            "text": results["documents"][0][i],
            "video_id": metadata["video_id"],
            "video_name": metadata["video_name"],
            "language": metadata["language"],
            "start": metadata["start"],
            "end": metadata["end"],
            "similarity": 1 - results["distances"][0][i]
        })

    return retrieved_chunks


# Test retrieval
if __name__ == "__main__":

    query = input("Enter your question: ")

    results = search_lectures(query)

    for rank, chunk in enumerate(results, 1):

        print("\n" + "=" * 60)
        print("Rank:", rank)
        print("Video:", chunk["video_name"])
        print("Language:", chunk["language"])
        print("Similarity:", round(chunk["similarity"], 4))
        print("Start:", chunk["start"])
        print("End:", chunk["end"])
        print("Text:", chunk["text"])
