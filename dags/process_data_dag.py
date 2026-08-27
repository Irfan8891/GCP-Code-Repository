from datetime import datetime
from airflow import DAG  # type: ignore[reportMissingImports]
from airflow.providers.google.cloud.operators.bigquery import (  # type: ignore[reportMissingImports]
    BigQueryExecuteQueryOperator,
)

# Define default arguments
default_args = {
    "owner": "airflow",
    "depends_on_past": False,
    "retries": 1,
}

# Define the DAG
with DAG(
    dag_id="gcp_sp_execution_workflow",
    schedule_interval=None,   # Run on demand; replace with cron string if needed
    start_date=datetime(2024, 1, 1),  # Replace with your desired start date
    catchup=False,
    default_args=default_args,
    description="Execute BigQuery stored procedure"
) as dag:

    # Example task: run a stored procedure
    execute_sp = BigQueryExecuteQueryOperator(
        task_id="execute_sp",
        sql="CALL `your_dataset.your_stored_procedure`();",
        use_legacy_sql=False,
    )
