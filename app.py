import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

# Page Config 
st.set_page_config(
    page_title="Shumail AI Chatbot",
    page_icon="🤖",
    layout="wide"
)

#loading css
def load_css():
    with open("style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

#added api key sir wali
load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

client = Groq(api_key=API_KEY)

# Session State 
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar 
with st.sidebar:

    st.markdown("# 🤖 ShuBot")

    st.markdown("### AI Assistant")

    st.divider()

    st.markdown("### 💡 Quick Prompts")

    if st.button("🐍 Explain Python"):
        st.session_state.prompt = "Explain Python in simple words."

    if st.button("📧 Write Email"):
        st.session_state.prompt = "Write a professional email."

    if st.button("📝 Summarize Text"):
        st.session_state.prompt = "Summarize this text."

    if st.button("💻 Generate Code"):
        st.session_state.prompt = "Write Python code."

    st.divider()

    if st.button("🗑 Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    chat_text = ""

    for msg in st.session_state.messages:

        chat_text += f"{msg['role']} : {msg['content']}\n\n"

    st.download_button(
        "📥 Download Chat",
        chat_text,
        file_name="chat_history.txt"
    )

#  Header 
st.markdown(
    """
    <div class="header">
        <h1>🤖 Shu AI Chatbot</h1>
        <p>Your Intelligent AI Assistant</p>
    </div>
    """,
    unsafe_allow_html=True
)

# Welcome statement
if len(st.session_state.messages) == 0:

    st.info(
        "👋 Welcome Shumail! Ask me anything about AI, Programming, Python, or General Knowledge."
    )

# Display Chat 

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# Chat Input

default_prompt = st.session_state.get("prompt", "")

prompt = st.chat_input(
    "Type your message here..."
)

if prompt:

    st.session_state.prompt = ""

    st.session_state.messages.append(
        {
            "role":"user",
            "content":prompt
        }
    )

    with st.chat_message("user"):

        st.markdown(prompt)

    formatted_messages = []

    for msg in st.session_state.messages:

        formatted_messages.append(
            {
                "role":msg["role"],
                "content":msg["content"]
            }
        )
    # AI Response

    try:

        with st.chat_message("assistant"):

            with st.spinner("🤖 Thinking..."):

                chat_completion = client.chat.completions.create(

                    model="llama-3.3-70b-versatile",

                    messages=formatted_messages,

                    temperature=0.7

                )

                reply = chat_completion.choices[0].message.content

                st.markdown(reply)

    except Exception as e:

        reply = f"❌ Error: {e}"

        st.error(reply)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": reply
        }
    )


#  Footer 

st.markdown(
    """
    <hr>
    <div style="text-align:center;color:gray;font-size:14px;">
        ⚡ Powered by <b>Groq Llama 3.3</b> • Built with ❤️ using Streamlit
    </div>
    """,
    unsafe_allow_html=True
)