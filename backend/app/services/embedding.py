from sentence_transformers import SentenceTransformer


class EmbeddingService:

    def __init__(self):
        self.model = SentenceTransformer(
            "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
        )

    def generate_embeddings(self, texts: list[str]):
        if not texts:
            return []

        embeddings = self.model.encode(
            texts,
            convert_to_numpy=True,
            show_progress_bar=True
        )

        return embeddings.tolist()

    def generate_query_embedding(self, query: str):
        embedding = self.model.encode(
            [query],
            convert_to_numpy=True
        )

        return embedding[0].tolist()