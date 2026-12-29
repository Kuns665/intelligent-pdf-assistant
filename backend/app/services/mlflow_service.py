import mlflow
from datetime import datetime
from pathlib import Path


class MLflowService:

    def __init__(self):
        # Dossier de stockage MLflow
        tracking_path = Path("backend/mlflow")
        tracking_path.mkdir(parents=True, exist_ok=True)

        # Base SQLite pour stocker les expériences
        database_path = (tracking_path / "mlflow.db").resolve()

        tracking_uri = f"sqlite:///{database_path.as_posix()}"

        mlflow.set_tracking_uri(tracking_uri)

        # Nom de l'expérience
        mlflow.set_experiment("intelligent-pdf-assistant-rag")

    def log_rag_result(
        self,
        question: str,
        answer: str,
        execution_time: float,
        sources_count: int,
        success: bool
    ):

        with mlflow.start_run():

            mlflow.log_param("question", question)
            mlflow.log_param("sources_count", sources_count)

            mlflow.log_metric("execution_time", execution_time)
            mlflow.log_metric("answer_length", len(answer))
            mlflow.log_metric("success", int(success))

            mlflow.set_tag("task", "rag")
            mlflow.set_tag("timestamp", datetime.now().isoformat())

            mlflow.log_text(answer, "answer.txt")