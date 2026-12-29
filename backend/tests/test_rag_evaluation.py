
from app.rag.rag_service import RAGService


def test_rag_multiple_questions():

    rag_service = RAGService()

    questions = [
        "Quels sont les cinq objectifs du projet ?",
        "Quelles sont les fonctionnalités destinées aux clients ?",
        "Quelles sont les fonctionnalités destinées aux fournisseurs ?",
        "Quelles technologies ont été utilisées pour développer l'application ?",
        "Quel est le chiffre d'affaires de l'entreprise ?"
    ]

    for question in questions:

        print("\n" + "=" * 70)
        print("QUESTION :", question)

        result = rag_service.ask(question)

        print("\nRÉPONSE :")
        print(result["answer"])

        print("\nSOURCES :")
        for source in result.get("sources", []):
            print(
                f"- Document : {source['document']} "
                f"| Page : {source['page']}"
            )

        assert result["answer"]
        assert result["sources"]
