import os
from pathlib import Path
import io
from dotenv import load_dotenv
from google.cloud import bigquery

load_dotenv()

# src/sql/load_bigquery.py -> parents[2] is retail-rag/
ROOT = Path(__file__).resolve().parents[2]
RAW_DIR = ROOT / "data" / "raw"
DATASET_ID = "retail_rag"

# Map clean BigQuery table names -> local CSV filenames
TABLES = {
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "products": "olist_products_dataset.csv",
    "customers": "olist_customers_dataset.csv",
    "category_translation": "product_category_name_translation.csv",
}

# Explicit schemas for tables where BigQuery autodetect cannot distinguish header from string rows
SCHEMAS = {
    "category_translation": [
        bigquery.SchemaField("product_category_name", "STRING"),
        bigquery.SchemaField("product_category_name_english", "STRING"),
    ],
}


def ensure_dataset(client: bigquery.Client, project_id: str, dataset_id: str) -> str:
    full_dataset_id = f"{project_id}.{dataset_id}"
    dataset = bigquery.Dataset(full_dataset_id)
    dataset.location = "US"
    # exists_ok=True makes this safe to re-run
    client.create_dataset(dataset, exists_ok=True)
    return full_dataset_id


def load_csv(
    client: bigquery.Client,
    table_id: str,
    csv_path: Path,
    schema: list[bigquery.SchemaField] | None = None,
) -> int:
    job_config = bigquery.LoadJobConfig(
        source_format=bigquery.SourceFormat.CSV,
        skip_leading_rows=1,
        schema=schema,
        autodetect=schema is None,
        # WRITE_TRUNCATE replaces the table on re-run instead of duplicating rows
        write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE,
    )
    raw_bytes = csv_path.read_bytes().removeprefix(b"\xef\xbb\xbf")
    job = client.load_table_from_file(
        io.BytesIO(raw_bytes), table_id, job_config=job_config
    )
    job.result()
    table = client.get_table(table_id)
    return table.num_rows


def main():
    project_id = os.environ["GCP_PROJECT_ID"]
    client = bigquery.Client(project=project_id)
    full_dataset_id = ensure_dataset(client, project_id, DATASET_ID)
    print(f"Dataset ready: {full_dataset_id}")

    for table_name, filename in TABLES.items():
        csv_path = RAW_DIR / filename
        if not csv_path.exists():
            raise FileNotFoundError(f"Missing CSV: {csv_path}")
        table_id = f"{full_dataset_id}.{table_name}"
        print(f"Loading {filename} -> {table_name}...")
        row_count = load_csv(client, table_id, csv_path, schema=SCHEMAS.get(table_name))
        print(f"  Loaded {row_count:,} rows")


if __name__ == "__main__":
    main()