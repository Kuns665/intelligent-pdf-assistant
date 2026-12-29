
import time

from app.rag.rag_service import RAGService
from app.services.mlflow_service import MLflowService


def main():
    rag_service = RAGService()
    mlflow_service = MLflowService()

    questions = [
        "Quels sont les cinq objectifs du projet ?",
        "Quelles sont les fonctionnalités destinées aux clients ?",
        "Quelles sont les fonctionnalités destinées aux fournisseurs ?",
        "Quelles technologies ont été utilisées pour développer l'application ?",
        "Quel est le chiffre d'affaires de l'entreprise ?"
    ]

    print("\n===== ÉVALUATION RAG AVEC MLFLOW =====")

    for question in questions:
        print("\n" + "=" * 60)
        print("QUESTION :", question)

        start_time = time.time()

        try:
            result = rag_service.ask(question)
            execution_time = time.time() - start_time

            answer = result.get("answer", "")
            sources = result.get("sources", [])
            success = bool(answer and sources)

            mlflow_service.log_rag_result(
                question=question,
                answer=answer,
                execution_time=execution_time,
                sources_count=len(sources),
                success=success
            )

            print("\nRÉPONSE :", answer)
            print("NOMBRE DE SOURCES :", len(sources))
            print("DURÉE :", round(execution_time, 2), "secondes")
            print("ENREGISTRÉ DANS MLFLOW :", success)

        except Exception as error:
            print("ERREUR :", error)

    print("\n===== ÉVALUATION TERMINÉE =====")


if __name__ == "__main__":
    main()
