import streamlit as st
import google.generativeai as genai
from functions import get_secret

api_key = get_secret("API_KEY")

genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-3.1-flash-lite")

temperature = st.sidebar.slider(
    label="Select the temperature",
    min_value=0.0,
    max_value=2.0,
    value=1.0
)

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if not st.session_state.chat_history:
    initial_message = "Hi! How can I help you?"
    st.session_state.chat_history.append(("assistant", initial_message))
    st.chat_message("assistant").write(initial_message)

user_message = st.chat_input("Type your message...")

if user_message:
    # Display previous chat messages
    for role, message in st.session_state.chat_history:
     st.chat_message(role).write(message)

    # Display the new chat message 
    st.chat_message("user").write(user_message)
    st.session_state.chat_history.append(("user", user_message))
    
    system_prompt = f"""
    You are an assistant.
    1. Always start every reply with \"Amr says: \"
    2. If the user inputs any insult or swear, replace it with asterisks.
    """
    full_input = f"{system_prompt}\n\nUser message:\n\"\"\"{user_message}\"\"\""
    context = [
        *[
            {"role": role, "parts": [{"text": msg}]} for role, msg in st.session_state.chat_history
        ],
        {"role": "user", "parts": [{"text": full_input}]}
    ]
    
    response = model.generate_content(
       context, 
       generation_config={
        "temperature": temperature,
        "max_output_tokens": 1000
        }
    )

    assistant_reply = response.text

    st.chat_message("assistant").write(assistant_reply)
    st.session_state.chat_history.append(("assistant", assistant_reply))