import os

from google.cloud import bigquery

from dotenv import load_dotenv
load_dotenv()

DATASET_ID= "retail_rag"

class RetailSQLClient:
    def __init__(self, project_id: str|None= None, dataset_id:str= DATASET_ID):
        self.project_id= project_id or os.environ["GCP_PROJECT_ID"]
        self.dataset_id= dataset_id
        self.prefix= f"`{self.project_id}.{self.dataset_id}`"
        self.client = bigquery.Client(project=self.project_id)

    def _run(self, sql: str, params:list | None= None)->dict:
        job_config= bigquery.QueryJobConfig(query_parameters= params or [])
        rows= [dict(row) for row in self.client.query(sql, job_config=job_config). result()]
        return {"sql": sql.strip(), "rows":rows}

    def top_categories_by_revenue(self, limit: int = 5) -> dict:
        sql = f"""
SELECT
    COALESCE(t.product_category_name_english, p.product_category_name, 'unknown') AS category,
    COUNT(DISTINCT oi.order_id) AS orders,
    ROUND(SUM(oi.price), 2) AS revenue
FROM {self.project_id}.{self.dataset_id}.order_items oi
JOIN {self.project_id}.{self.dataset_id}.orders o
    ON oi.order_id = o.order_id
JOIN {self.project_id}.{self.dataset_id}.products p
    ON oi.product_id = p.product_id
LEFT JOIN {self.project_id}.{self.dataset_id}.category_translation t
    ON p.product_category_name = t.product_category_name
WHERE o.order_status = 'delivered'
GROUP BY category
ORDER BY revenue DESC
LIMIT @limit
"""
        params = [bigquery.ScalarQueryParameter("limit", "INT64", limit)]
        return self._run(sql, params)
    def sales_by_state(self, limit: int = 10) -> dict:
        sql = f"""
SELECT
    c.customer_state AS state,
    COUNT(DISTINCT o.order_id) AS orders,
    ROUND(SUM(oi.price), 2) AS revenue
FROM {self.project_id}.{self.dataset_id}.order_items oi
JOIN {self.project_id}.{self.dataset_id}.orders o
    ON oi.order_id = o.order_id
JOIN {self.project_id}.{self.dataset_id}.customers c
    ON o.customer_id = c.customer_id
WHERE o.order_status = 'delivered'
GROUP BY state
ORDER BY revenue DESC
LIMIT @limit
"""
        params = [bigquery.ScalarQueryParameter("limit", "INT64", limit)]
        return self._run(sql, params)
    def monthly_sales_trend(self, limit: int = 12) -> dict:
        sql = f"""
SELECT
    FORMAT_TIMESTAMP('%Y-%m', o.order_purchase_timestamp) AS month,
    COUNT(DISTINCT o.order_id) AS orders,
    ROUND(SUM(oi.price), 2) AS revenue
FROM {self.project_id}.{self.dataset_id}.order_items oi
JOIN {self.project_id}.{self.dataset_id}.orders o
    ON oi.order_id = o.order_id
WHERE o.order_status = 'delivered'
GROUP BY month
ORDER BY month DESC
LIMIT @limit
"""
        params = [bigquery.ScalarQueryParameter("limit", "INT64", limit)]
        return self._run(sql, params)
    def late_deliveries_by_state(self, limit: int = 10) -> dict:
        sql = f"""
SELECT
    c.customer_state AS state,
    COUNT(*) AS delivered_orders,
    COUNTIF(o.order_delivered_customer_date > o.order_estimated_delivery_date) AS late_orders,
    ROUND(100.0 * SAFE_DIVIDE(
        COUNTIF(o.order_delivered_customer_date > o.order_estimated_delivery_date),
        COUNT(*)
    ), 2) AS late_pct
FROM {self.project_id}.{self.dataset_id}.orders o
JOIN {self.project_id}.{self.dataset_id}.customers c
    ON o.customer_id = c.customer_id
WHERE o.order_status = 'delivered'
  AND o.order_delivered_customer_date IS NOT NULL
  AND o.order_estimated_delivery_date IS NOT NULL
GROUP BY state
HAVING delivered_orders >= 50
ORDER BY late_pct DESC
LIMIT @limit
"""
        params = [bigquery.ScalarQueryParameter("limit", "INT64", limit)]
        return self._run(sql, params)
if __name__ == "__main__":
    sql_client = RetailSQLClient()
    for name, res in [
        ("Top 5 categories", sql_client.top_categories_by_revenue(5)),
        ("Top 5 states", sql_client.sales_by_state(5)),
        ("Late deliveries by state", sql_client.late_deliveries_by_state(5)),
    ]:
        print(f"\n=== {name} ===")
        for row in res["rows"]:
            print(" ", row)