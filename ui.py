import streamlit as st
import requests

# Streamlit App Configuration
st.set_page_config(page_title="LangGraph Agent UI", layout="centered")

# Define API endpoint
API_URL = "http://127.0.0.1:8000/chat"

# Predefined models
MODEL_NAMES = [
    "llama-3.1-8b-instant",
    "llama-3.3-70b-versatile"
]

# Streamlit UI Elements
st.title("LangGraph Chatbot Agent")
st.write("Interact with the LangGraph-based agent using this interface.")

# Input box for system prompt
given_system_prompt = st.text_area(
    "Define your AI Agent:", height=100, placeholder="Type your system prompt here..."
)

# Dropdown for selecting the model
selected_model = st.selectbox("Select Model:", MODEL_NAMES)

# Input box for user messages
user_input = st.text_area(
    "Enter your message(s):", height=150, placeholder="Type your message here..."
)

# Button to send the query
if st.button("Submit"):
    if user_input.strip():
        try:
            # Send the input to the FastAPI backend
            payload = {
                "messages": [user_input],
                "model_name": selected_model,
                "system_prompt": given_system_prompt,
            }

            response = requests.post(API_URL, json=payload)

            if response.status_code == 200:
                try:
                    response_data = response.json()
                except Exception:
                    st.error("Backend returned invalid JSON.")
                    st.text(response.text)  # Debug raw backend output
                    st.stop()

                if "error" in response_data:
                    st.error(response_data["error"])
                else:
                    ai_responses = []
                    if "messages" in response_data:
                        ai_responses = [
                            msg.get("content", "")
                            for msg in response_data["messages"]
                            if msg.get("type") == "ai"
                        ]
                    elif "response" in response_data:
                        ai_responses = [response_data["response"]]

                    if ai_responses:
                        st.subheader("Agent Response:")
                        st.markdown(f"**Final Response:** {ai_responses[-1]}")
                    else:
                        st.warning("No AI response found in the backend output.")
            else:
                st.error(f"Request failed with status code {response.status_code}")
                st.text(response.text)
        except Exception as e:
            st.error(f"An error occurred: {e}")
    else:
        st.warning("Please enter a message before clicking 'Submit'.")
