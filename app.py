import streamlit as st
from google import genai
from google.genai import types

# 1. Page Setup
st.set_page_config(page_title="Gyasi Personal AI", page_icon="🤖")
st.title("🤖 My Personal AI Assistant")

# 2. Connect to Gemini (Paste your API key inside the quotes)
client = genai.Client()

# 3. Give your AI a personality & role
SYSTEM_PROMPT = """
You are a helpful, smart, and friendly personal assistant for a Computer Science student named Gyasi Samuel Afreh. 
Keep your answers clear, practical, and easy to understand.
"""

# 4. Remember chat history so it can hold a conversation
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages on the webpage
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# 5. Handle new user input
if user_prompt := st.chat_input("Qwame you can ask me anything..."):
    # Show your message
    st.session_state.messages.append({"role": "user", "content": user_prompt})
    with st.chat_message("user"):
        st.markdown(user_prompt)

    # Generate and show AI reply
    with st.chat_message("assistant"):
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=[m["content"] for m in st.session_state.messages],
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT
            )
        )
        st.markdown(response.text)
        st.session_state.messages.append({"role": "assistant", "content": response.text})
