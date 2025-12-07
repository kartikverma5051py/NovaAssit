import streamlit as st
from typing import Dict
from langgraph_workflow import run_customer_support

# ----------------------------------------------------
# Page Config (Dark Mode)
# ----------------------------------------------------
st.set_page_config(
    page_title="NovaAssist",
    layout="wide",
    page_icon="🤖"
)

# ----------------------------------------------------
# GLOBAL DARK THEME CSS (Matches your screenshot)
# ----------------------------------------------------
st.markdown("""
<style>

html, body, [class*="css"]  {
    background-color: #0f1116 !important;
    color: #e5e5e5 !important;
    font-family: 'Inter', sans-serif;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #1a1c23 !important;
    padding-top: 40px;
    border-right: 1px solid #2b2d33;
}

/* Sidebar icons */
.sidebar-item {
    font-size: 17px;
    padding: 12px 5px;
    border-radius: 8px;
    cursor: pointer;
}
.sidebar-item:hover {
    background-color: #2c2f39;
}

/* Top header buttons */
.header-btn {
    background-color: #1c1f27;
    padding: 8px 16px;
    border-radius: 8px;
    border: 1px solid #2f313a;
    color: #e5e5e5;
    margin-right: 10px;
}

/* Title */
.title {
    font-size: 40px;
    font-weight: 700;
    margin-top: 40px;
    text-align: center;
}
.subtitle {
    text-align: center;
    margin-bottom: 40px;
    color: #9ca3af;
}

/* Chat Bubbles */
.chat-bot {
    background: #1f222a;
    padding: 14px 18px;
    border-radius: 12px;
    width: fit-content;
    margin-bottom: 12px;
    max-width: 75%;
    border: 1px solid #2d2f36;
}

.chat-user {
    background: #3b82f6;
    padding: 14px 18px;
    border-radius: 12px;
    width: fit-content;
    margin-bottom: 12px;
    margin-left: auto;
    max-width: 75%;
    color: white;
}

/* Chat input bar */
div[data-testid="stChatInputContainer"] {
    background-color: #1a1c23 !important;
    border-top: 1px solid #2b2d33 !important;
    padding: 20px 20px;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------------------------------
# Session State
# ----------------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ----------------------------------------------------
# SIDEBAR - EXACT LIKE SCREENSHOT
# ----------------------------------------------------
with st.sidebar:

    st.markdown("<div class='sidebar-item'>💬 Chats</div>", unsafe_allow_html=True)
    st.markdown("<div class='sidebar-item'>🕒 History</div>", unsafe_allow_html=True)
    st.markdown("<div class='sidebar-item'>⚙️ Settings</div>", unsafe_allow_html=True)

    # st.markdown("---")
    st.markdown("<div class='sidebar-item'>  ⬆ Uploads</div>", unsafe_allow_html=True)

    # uploaded = st.file_uploader("Upload Document", accept_multiple_files=True)


# ----------------------------------------------------
# TOP HEADER (New Chat, Model, Deploy, Settings)
# ----------------------------------------------------


# ----------------------------------------------------
# MAIN UI — EXACT TITLE LIKE SCREENSHOT
# ----------------------------------------------------
st.markdown("<div class='title'>NovaAssist</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>How can I help you today?</div>", unsafe_allow_html=True)


# ----------------------------------------------------
# CHAT MESSAGE RENDERING
# ----------------------------------------------------
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f"<div class='chat-user'>{msg['content']}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='chat-bot'>{msg['content']}</div>", unsafe_allow_html=True)


# ----------------------------------------------------
# INPUT BOX
# ----------------------------------------------------
user_input = st.chat_input("Type your message...")

if user_input:

    st.session_state.messages.append({"role": "user", "content": user_input})

    # Agent call
    result: Dict[str, str] = run_customer_support(user_input)
    category = result.get("category")
    response = result.get("response")

    bot_msg = f"**Category:** {category}<br><br>**Answer:** {response}"

    st.session_state.messages.append({"role": "assistant", "content": bot_msg})

    st.rerun()
