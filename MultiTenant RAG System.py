import os
import time
import requests
import streamlit as st
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

SEARCH_ENDPOINT = os.getenv("SEARCH_ENDPOINT")  # Azure Cognitive Search endpoint
SEARCH_API_KEY = os.getenv("SEARCH_API_KEY")    # Azure Cognitive Search API key
OPENAI_ENDPOINT = os.getenv("OPENAI_ENDPOINT")  # Azure OpenAI endpoint (full endpoint)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")    # Azure OpenAI API key


def query_cognitive_search(user, query):
    """
    Query Azure Cognitive Search for context.
    """
    # Use the user-specific index name
    index_name = f"{user}-index"

    headers = {
        "Content-Type": "application/json",
        "api-key": SEARCH_API_KEY
    }

    search_url = f"{SEARCH_ENDPOINT}/indexes/{index_name}/docs/search?api-version=2023-11-01"
    search_payload = {
        "search": query,
        "top": 3,
        "select": "content",
        "queryType": "full"
    }

    try:
        response = requests.post(search_url, headers=headers, json=search_payload)
        response.raise_for_status()

        search_results = response.json().get("value", [])
        context = " ".join([result.get("content", "") for result in search_results])

        return context

    except requests.RequestException as e:
        st.error(f"Error querying Cognitive Search: {e}")
        raise



def query_azure_openai(conversation_history):
    """
    Query Azure OpenAI Chat Completion endpoint with retry logic for 429 errors.
    """
    headers = {
        "Content-Type": "application/json",
        "api-key": OPENAI_API_KEY
    }

    url = os.getenv("OPENAI_ENDPOINT")
    payload = {
        "messages": conversation_history,
        "max_tokens": 100,  # Reduced max_tokens for efficiency
        "temperature": 0.7
    }

    retries = 3
    for attempt in range(retries):
        try:
            response = requests.post(url, headers=headers, json=payload)
            response.raise_for_status()
            return response.json()["choices"][0]["message"]["content"].strip()

        except requests.RequestException as e:
            if response.status_code == 429 and attempt < retries - 1:
                wait_time = (2 ** attempt) * 5  # Exponential backoff: 5s, 10s, 20s
                st.warning(f"Rate limit hit. Retrying in {wait_time} seconds...")
                time.sleep(wait_time)
            else:
                st.error(f"Error querying Azure OpenAI: {e}")
                raise


def initialize_user(user_id):
    if f"conversation_history_{user_id}" not in st.session_state:
        st.session_state[f"conversation_history_{user_id}"] = [{"role": "system", "content": "You are an AI assistant helping the user."}]


def render_user_interface(user_id, position):
    st.subheader(f"User {user_id}")

    user = st.selectbox(f"Select an Index for User {user_id}", ["jerry", "ravi", "harry", "jordie"], key=f"index_{user_id}", on_change=lambda: st.session_state[f"conversation_history_{user_id}"].clear())

    if st.button(f"Clear Chat History for User {user_id}"):
        st.session_state[f"conversation_history_{user_id}"] = [{"role": "system", "content": "You are an AI assistant helping the user."}]
        st.success(f"Chat history for User {user_id} cleared.")

    query = st.text_input(f"Enter your query for User {user_id}", key=f"query_{user_id}")

    if st.button(f"Submit Query for User {user_id}") and query:
        try:
            if len(st.session_state[f"conversation_history_{user_id}"]) == 1:
                context = query_cognitive_search(user, query)
                st.session_state[f"conversation_history_{user_id}"] .append({"role": "user", "content": f"Context: {context}\n\nQuestion: {query}"})
            else:
                st.session_state[f"conversation_history_{user_id}"] .append({"role": "user", "content": query})

            ai_response = query_azure_openai(st.session_state[f"conversation_history_{user_id}"])
            st.session_state[f"conversation_history_{user_id}"] .append({"role": "assistant", "content": ai_response})

            st.success(f"AI for User {user_id}: {ai_response}")

        except Exception as e:
            st.error(f"An error occurred for User {user_id}: {e}")

    if st.checkbox(f"Show Conversation History for User {user_id}"):
        st.markdown("### Conversation History")
        for message in st.session_state[f"conversation_history_{user_id}"]:
            if message["role"] == "user":
                st.markdown(f"<div style='margin-bottom: 10px;'><strong>You:</strong> {message['content']}</div>", unsafe_allow_html=True)
            elif message["role"] == "assistant":
                st.markdown(f"<div style='margin-bottom: 10px;'><strong>AI:</strong> {message['content']}</div>", unsafe_allow_html=True)


# Streamlit GUI
st.title("Milia Marketing AI Assistant")
st.markdown("Select the user & you good to go !!")

# Initialize Users
user_ids = [1]
if "user_ids" in st.session_state:
    user_ids = st.session_state["user_ids"]
else:
    st.session_state["user_ids"] = user_ids

if st.button("Add New User"):
    new_user_id = len(user_ids) + 1
    user_ids.append(new_user_id)
    st.session_state["user_ids"] = user_ids
    initialize_user(new_user_id)

# Remove User Feature
if len(user_ids) > 1:
    selected_user_to_remove = st.selectbox("Select a User to Remove", user_ids, key="remove_user")
    if st.button("Remove Selected User"):
        user_ids.remove(selected_user_to_remove)
        st.session_state["user_ids"] = user_ids
        st.session_state.pop(f"conversation_history_{selected_user_to_remove}", None)
        st.success(f"User {selected_user_to_remove} removed.")

# Display Users
columns = st.columns(2)

for i, user_id in enumerate(user_ids):
    with columns[i % 2]:
        initialize_user(user_id)
        render_user_interface(user_id, "left" if i % 2 == 0 else "right")