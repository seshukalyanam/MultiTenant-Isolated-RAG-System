import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

SEARCH_ENDPOINT = os.getenv("SEARCH_ENDPOINT")  # Azure Cognitive Search endpoint
SEARCH_API_KEY = os.getenv("SEARCH_API_KEY")    # Azure Cognitive Search API key
OPENAI_ENDPOINT = os.getenv("OPENAI_ENDPOINT")  # Azure OpenAI endpoint
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")    # Azure OpenAI API key
OPENAI_DEPLOYMENT_NAME = os.getenv("OPENAI_DEPLOYMENT_NAME")  # OpenAI deployment name

def query_azure_openai(prompt):
    """Query Azure OpenAI using the REST API."""
    headers = {
        "Content-Type": "application/json",
        "api-key": OPENAI_API_KEY
    }
    data = {
        "prompt": prompt,
        "max_tokens": 150,
        "temperature": 0.7
    }
    # Construct the correct URL
    url = f"{OPENAI_ENDPOINT}/openai/deployments/{OPENAI_DEPLOYMENT_NAME}/completions?api-version=2024-10-21"
    
    # Make the API request
    response = requests.post(url, headers=headers, json=data)
    print(f"Azure OpenAI Response Status: {response.status_code}")
    print(f"Azure OpenAI Response Body: {response.text}")
    response.raise_for_status()
    
    return response.json()["choices"][0]["text"].strip()


def query_system(user, query):
    """Query Cognitive Search and Azure OpenAI."""
    # Use the user-specific index name
    index_name = f"{user}-index"  # Ensure the index matches the manually created one

    # Search Azure Cognitive Search
    headers = {
        "Content-Type": "application/json",
        "api-key": SEARCH_API_KEY
    }
    search_url = f"{SEARCH_ENDPOINT}/indexes/{index_name}/docs/search?api-version=2023-11-01"
    search_payload = {
        "search": query,
        "top": 5,  # Retrieve top 5 matches
        "queryType": "full"  # Use full-text search
    }
    search_response = requests.post(search_url, headers=headers, json=search_payload)
    search_response.raise_for_status()
    search_results = search_response.json()["value"]

    # Combine context from the search results
    context = " ".join([result["content"] for result in search_results])

    # Generate a response using Azure OpenAI
    prompt = f"Context: {context}\nQuestion: {query}\nAnswer:"
    return query_azure_openai(prompt)

# Interactive Query System
if __name__ == "__main__":
    print("Available users: jerry, ravi")
    user = input("Enter user (jerry/ravi): ").strip().lower()
    if user not in ["jerry", "ravi"]:
        print("Invalid user.")
    else:
        query = input("Enter your query: ")
        response = query_system(user, query)
        print(f"Response: {response}")
