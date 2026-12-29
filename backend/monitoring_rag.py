
import sqlite3
from pathlib import Path

import pandas as pd
from evidently import Report
from evidently.presets import DataDriftPreset


BASE_DIR = Path(__file__).resolve().parent
MLFLOW_DB = BASE_DIR / "mlflow" / "mlflow.db"
OUTPUT_DIR = BASE_DIR / "data" / "evaluation"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def load_mlflow_metrics():
    connection = sqlite3.connect(MLFLOW_DB)

    query = """
    SELECT
        m.key AS metric,
        m.value AS value,
        r.run_uuid AS run_id,
        r.start_time AS start_time
    FROM metrics m
    JOIN runs r ON m.run_uuid = r.run_uuid
    """

    df = pd.read_sql_query(query, connection)
    connection.close()

    if df.empty:
        raise ValueError("Aucune métrique MLflow trouvée.")

    df = df.pivot(
        index=["run_id", "start_time"],
        columns="metric",
        values="value"
    ).reset_index()

    df = df.sort_values("start_time")

    return df


def main():
    print("===== MONITORING RAG AVEC EVIDENTLY =====")

    df = load_mlflow_metrics()

    print("\nNombre total de runs :", len(df))

    if len(df) < 4:
        raise ValueError(
            "Il faut au moins 4 runs pour effectuer la comparaison."
        )

    # 70 % des runs les plus anciens servent de référence
    split_index = int(len(df) * 0.7)

    reference_data = df.iloc[:split_index].copy()
    current_data = df.iloc[split_index:].copy()

    # Retirer les identifiants et timestamps
    columns_to_compare = [
        "execution_time",
        "answer_length",
        "success"
    ]

    reference_data = reference_data[columns_to_compare]
    current_data = current_data[columns_to_compare]

    print("\nRuns de référence :", len(reference_data))
    print("Runs récents :", len(current_data))

    print("\nMoyennes de référence :")
    print(reference_data.mean())

    print("\nMoyennes récentes :")
    print(current_data.mean())

    report = Report([
        DataDriftPreset()
    ])

    result = report.run(
        current_data=current_data,
        reference_data=reference_data
    )

    report_path = OUTPUT_DIR / "rag_monitoring_report.html"

    result.save_html(str(report_path))

    print("\nRapport Evidently généré :")
    print(report_path)


if __name__ == "__main__":
    main()
