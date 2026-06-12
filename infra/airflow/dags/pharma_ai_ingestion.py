from __future__ import annotations

from datetime import datetime

try:
    from airflow.decorators import dag, task
except ImportError:  # Allows static analysis and tests without Airflow installed.
    dag = None
    task = None


if dag and task:

    @dag(schedule="@weekly", start_date=datetime(2026, 1, 1), catchup=False)
    def pharma_ai_ingestion() -> None:
        @task
        def ingest_chembl() -> str:
            return "ChEMBL ingestion contract executed"

        @task
        def ingest_openfda() -> str:
            return "OpenFDA/FAERS ingestion contract executed"

        ingest_chembl()
        ingest_openfda()

    pharma_ai_ingestion()

