from app.rag.rag_service import RAGService


def test_rag_answer():

    rag = RAGService()

    question = "Quels sont les objectifs et les fonctionnalités de l'application développée dans ce projet ?"

    result = rag.ask(question)

    print("\nQuestion :", result["question"])
    print("\nRéponse :", result["answer"])
    print("\nSources :", result["sources"])

    assert result["answer"]
    assert len(result["sources"]) > 0