"""M0 exit test: prove BigQuery and the LLM both work."""
import os
from dotenv import load_dotenv
from google.cloud import bigquery
from google import genai

load_dotenv()  # reads the .env file into environment variables

# 1. BigQuery
bq = bigquery.Client(project=os.environ["GCP_PROJECT_ID"])
rows = bq.query("SELECT 'BigQuery works' AS msg").result()
print([row.msg for row in rows])

# 2. LLM
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
response = client.models.generate_content(
    model="gemini-3.8-flash",  # CHECK AI Studio for the current model name
    contents="Reply with exactly: LLM works",
)
print(response.text)