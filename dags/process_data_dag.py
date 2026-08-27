from datetime import datetime
from airflow import DAG
from airflow.providers.google.cloud.operators.bigquery import BigQueryExecuteQueryOperator

with DAG(
    dag_id="gcp_sp_execution_workflow",
    schedule_interval="@daily",
    start_date=datetime(2024, 1, 1),
    catchup=False,
) as dag:

    # Task calling the BigQuery Stored Procedure
    run_stored_procedure = BigQueryExecuteQueryOperator(
        task_id="run_sp_process_data",
        sql="CALL `able-tide-393218.demo_dataset.sp_process_data`();",
        use_legacy_sql=False,
    )

    run_stored_procedure