
import chromadb
from pathlib import Path


class VectorStore:

    def __init__(self, db_path=None):

        if db_path is None:
            db_path = (
                Path(__file__).resolve().parents[2]
                / "data"
                / "chroma"
            )

        db_path = Path(db_path)
        db_path.mkdir(parents=True, exist_ok=True)

        self.client = chromadb.PersistentClient(
            path=str(db_path)
        )

        self.collection = self.client.get_or_create_collection(
            name="pdf_documents",
            metadata={"hnsw:space": "cosine"}
        )

    def add_documents(
        self,
        chunks,
        embeddings,
        document_name,
        metadatas=None
    ):

        if len(chunks) != len(embeddings):
            raise ValueError(
                "Le nombre de chunks et d'embeddings doit correspondre."
            )

        if not chunks:
            return

        ids = [
            f"{document_name}_{i}"
            for i in range(len(chunks))
        ]

        if metadatas is None:
            metadatas = [
                {
                    "document": document_name,
                    "chunk_index": i
                }
                for i in range(len(chunks))
            ]

        self.collection.upsert(
            ids=ids,
            documents=chunks,
            embeddings=embeddings,
            metadatas=metadatas
        )

    def search(self, query_embedding, n_results=3):

        if self.collection.count() == 0:
            return []

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=min(
                n_results,
                self.collection.count()
            )
        )

        return results
