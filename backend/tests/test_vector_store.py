
from app.services.vector_store import VectorStore


def test_add_and_search_documents(tmp_path):

    store = VectorStore(db_path=tmp_path / "chroma_test")

    chunks = [
        "Le commerce électronique permet de vendre des produits en ligne.",
        "Python est un langage de programmation.",
        "FastAPI permet de créer des API avec Python."
    ]

    embeddings = [
        [0.1, 0.2, 0.3],
        [0.4, 0.5, 0.6],
        [0.7, 0.8, 0.9]
    ]

    store.add_documents(
        chunks=chunks,
        embeddings=embeddings,
        document_name="test_document"
    )

    results = store.search(
        query_embedding=[0.1, 0.2, 0.3],
        n_results=2
    )

    assert len(results["documents"][0]) == 2
    assert len(results["ids"][0]) == 2


def test_empty_search(tmp_path):

    store = VectorStore(db_path=tmp_path / "chroma_empty")

    assert store.search([0.1, 0.2, 0.3]) == []