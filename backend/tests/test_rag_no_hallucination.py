
from app.rag.rag_service import RAGService


def test_rag_unknown_information():

    rag_service = RAGService()

    question = "Quelles technologies de programmation ont été utilisées ?"

    result = rag_service.ask(question)

    print("\nQUESTION :", question)
    print("\nRÉPONSE :", result["answer"])
    print("\nSOURCES :", result["sources"])

    assert result["answer"]
    assert "PHP" not in result["answer"]
    assert "Laravel" not in result["answer"]
    assert "React" not in result["answer"]
    assert "Docker" not in result["answer"]
