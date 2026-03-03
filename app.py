import streamlit as st
from huggingface_hub import InferenceClient

# ==============================
# CONFIG
# ==============================

MY_TOKEN = ""   # 🔴 Replace this
model_id = "Qwen/Qwen2.5-7B-Instruct"

client = InferenceClient(api_key=MY_TOKEN)

# ==============================
# SESSION MEMORY
# ==============================

if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        {
            "role": "system",
            "content": "You are Gale Bot. You are helpful, slightly sarcastic, and very smart like the wind free and strong."
        }
    ]

# ==============================
# UI HEADER
# ==============================

st.title("🤖 Gale Bot - Personal AI Assistant")

# Display previous messages
for msg in st.session_state.chat_history:
    if msg["role"] == "user":
        st.chat_message("user").write(msg["content"])
    elif msg["role"] == "assistant":
        st.chat_message("assistant").write(msg["content"])

# ==============================
# CHAT INPUT
# ==============================

user_input = st.chat_input("Ask Gale something...")

if user_input:

    # Show user message
    st.chat_message("user").write(user_input)

    # Add user message to memory
    st.session_state.chat_history.append(
        {"role": "user", "content": user_input}
    )

    response_text = ""

    # Stream response
    with st.chat_message("assistant"):
        message_placeholder = st.empty()

        try:
            stream = client.chat.completions.create(
                model=model_id,
                messages=st.session_state.chat_history,
                max_tokens=500,
                stream=True,
            )

            for chunk in stream:
                content = chunk.choices[0].delta.content
                if content:
                    response_text += content
                    message_placeholder.markdown(response_text)

        except Exception as e:
            response_text = f"Error: {e}"

    # Save assistant response to memory
    st.session_state.chat_history.append(
        {"role": "assistant", "content": response_text}
    )