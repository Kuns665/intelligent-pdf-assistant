from app.services.embedding import EmbeddingService


def test_generate_embeddings():
    service = EmbeddingService()

    texts = [
        "L'intelligence artificielle transforme le monde.",
        "Le commerce électronique permet de vendre en ligne.",
        "Le développement informatique utilise plusieurs technologies."
    ]

    embeddings = service.generate_embeddings(texts)

    assert len(embeddings) == 3
    assert len(embeddings[0]) > 0
    assert len(embeddings[0]) == len(embeddings[1])


def test_query_embedding():
    service = EmbeddingService()

    embedding = service.generate_query_embedding(
        "Qu'est-ce que le commerce électronique ?"
    )

    assert len(embedding) > 0