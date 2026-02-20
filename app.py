import streamlit as st
import google.generativeai as genai

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="Language Learning Companion",
    page_icon="🌍",
    layout="wide"
)

# ----------------------------
# LOAD GEMINI
# ----------------------------
try:
    GEMINI_API_KEY = st.secrets["GEMINI_API_KEY"]
except:
    st.error("Add GEMINI_API_KEY in Streamlit Cloud → Settings → Secrets")
    st.stop()

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("models/gemini-2.5-flash")

# ----------------------------
# HEADER
# ----------------------------
st.title("🌍 Language Learning Companion")
st.markdown("Practice speaking, grammar, and vocabulary in real-time.")

# ----------------------------
# SETTINGS
# ----------------------------
col1, col2 = st.columns([1, 1.2])

with col1:
    language = st.selectbox(
        "Choose Language",
        ["Spanish", "French", "German", "Japanese", "English", "Italian"]
    )

    level = st.selectbox(
        "Difficulty Level",
        ["Beginner", "Intermediate", "Advanced"]
    )

    focus = st.selectbox(
        "Learning Focus",
        ["Conversation", "Grammar", "Vocabulary", "Mixed"]
    )

# ----------------------------
# SESSION MEMORY
# ----------------------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ----------------------------
# DISPLAY CHAT
# ----------------------------
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ----------------------------
# USER INPUT
# ----------------------------
user_input = st.chat_input("Start practicing...")

if user_input:

    st.session_state.chat_history.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.spinner("Analyzing and responding..."):

        prompt = f"""
You are a helpful language tutor.

Language: {language}
Level: {level}
Focus: {focus}

Respond in the target language (unless beginner).
Correct grammar gently.
Explain mistakes briefly.
Introduce 1-2 new vocabulary words.
Encourage continued conversation.

User message:
{user_input}
"""

        response = model.generate_content(prompt)
        reply = response.text

    st.session_state.chat_history.append({"role": "assistant", "content": reply})

    with st.chat_message("assistant"):
        st.markdown(reply)

# ----------------------------
# DOWNLOAD BUTTON
# ----------------------------
if st.session_state.chat_history:
    full_chat = ""
    for msg in st.session_state.chat_history:
        full_chat += f"{msg['role'].upper()}: {msg['content']}\n\n"

    st.download_button(
        "⬇ Download Conversation",
        data=full_chat,
        file_name="language_practice.txt",
        mime="text/plain"
    )