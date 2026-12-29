from app.services.embedding import EmbeddingService
from app.services.vector_store import VectorStore


def test_search_documents():

    embedding_service = EmbeddingService()
    vector_store = VectorStore()

    question = "Quels sont les objectifs et les fonctionnalités de l'application développée dans ce projet ?"

    query_embedding = embedding_service.generate_query_embedding(
        question
    )

    results = vector_store.search(
        query_embedding=query_embedding,
        n_results=10
    )

    print("\n========== PASSAGES RETROUVÉS ==========")

    for i, document in enumerate(results["documents"][0]):

        metadata = results["metadatas"][0][i]

        print(f"\nPassage {i + 1}")
        print("Document :", metadata["document"])
        print("Page :", metadata["page"])
        print("Contenu :")
        print(document)

    assert results["documents"]