
import streamlit as st
from src.ai_assistant import generate_career_guidance

st.set_page_config(
    page_title="CareerCompass AI Assistant",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 CareerCompass AI")
st.subheader("Your Personal AI Career Assistant")

st.write(
    "Ask questions about careers, Data Science, AI, "
    "skills, resumes, interviews and learning plans."
)

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Display previous messages
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept a new question
user_prompt = st.chat_input(
    "Ask CareerCompass AI anything..."
)

if user_prompt:
    st.session_state.chat_history.append({
        "role": "user",
        "content": user_prompt
    })

    with st.chat_message("user"):
        st.markdown(user_prompt)

    with st.chat_message("assistant"):
        with st.spinner("CareerCompass AI is thinking..."):
            answer = generate_career_guidance(user_prompt)
            st.markdown(answer)

    st.session_state.chat_history.append({
        "role": "assistant",
        "content": answer
    })

if st.button("Clear Chat"):
    st.session_state.chat_history = []
    st.rerun()
