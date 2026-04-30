import os
import requests
from pypdf import PdfReader
from dotenv import load_dotenv

load_dotenv()

SEARCH_ENDPOINT = os.getenv("SEARCH_ENDPOINT")
SEARCH_API_KEY = os.getenv("SEARCH_API_KEY")

def create_index(user):
    """Create an index in Azure Cognitive Search."""
    index_name = f"{user}-index"
    headers = {
        "Content-Type": "application/json",
        "api-key": SEARCH_API_KEY
    }

    # Define the index schema
    index_schema = {
        "name": index_name,
        "fields": [
            {"name": "id", "type": "Edm.String", "key": True},
            {"name": "content", "type": "Edm.String", "searchable": True},
            {"name": "user", "type": "Edm.String", "filterable": True}
        ]
    }

    # Create the index
    response = requests.put(
        f"{SEARCH_ENDPOINT}/indexes/{index_name}?api-version=2024-03-01-preview",
        headers=headers,
        json=index_schema
    )
    response.raise_for_status()
    print(f"Index '{index_name}' created successfully.")

def ingest_data(user, file_path):
    """Ingest PDF data into the Cognitive Search index."""
    # Ensure the index exists
    create_index(user)

    # Extract text from the PDF
    reader = PdfReader(file_path)
    content = " ".join([page.extract_text() for page in reader.pages])

    # Prepare document for ingestion
    document = {
        "value": [
            {
                "id": user,
                "content": content,
                "user": user
            }
        ]
    }

    # Upload the document
    headers = {
        "Content-Type": "application/json",
        "api-key": SEARCH_API_KEY
    }
    response = requests.post(
        f"{SEARCH_ENDPOINT}/indexes/{user}-index/docs/index?api-version=2024-03-01-preview",
        headers=headers,
        json=document
    )
    response.raise_for_status()
    print(f"Document for '{user}' ingested successfully.")

# Example Usage
if __name__ == "__main__":
    ingest_data("jerry", "data/jerry/llm_compiler.pdf")
    ingest_data("ravi", "data/ravi/dense_x_retrieval.pdf")
