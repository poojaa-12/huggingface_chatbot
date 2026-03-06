import streamlit as st
from datetime import datetime

def initialize_state():
    if "chat_sessions" not in st.session_state:
        st.session_state.chat_sessions = {}
    if "session_titles" not in st.session_state:
        st.session_state.session_titles = {}
    if "active_session" not in st.session_state:
        sid = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        st.session_state.active_session = sid
        st.session_state.chat_sessions[sid] = []
        st.session_state.session_titles[sid] = "New Chat"

def render_session_switcher():
    st.sidebar.markdown("---")
    st.sidebar.subheader("📁 Previous Chats")

    if st.sidebar.button("🧹 New Chat"):
        new_sid = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        st.session_state.active_session = new_sid
        st.session_state.chat_sessions[new_sid] = []
        st.session_state.session_titles[new_sid] = "New Chat"

    for sid in sorted(st.session_state.chat_sessions.keys(), reverse=True):
        title = st.session_state.session_titles.get(sid, sid)
        if st.sidebar.button(title, key=f"session_{sid}"):
            st.session_state.active_session = sid

def render():
    initialize_state()
    render_session_switcher()
