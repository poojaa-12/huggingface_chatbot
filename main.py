import os
import re
import streamlit as st
from dotenv import load_dotenv
from datetime import datetime
import time

from features import chat_ui, sidebar_settings, prompt_template, session_manager, export_tools, theme_toggle
from utils import llm_client, streaming
from config import constants

# Load environment variables
load_dotenv(".env", override=True)
HF_API_TOKEN = os.getenv("HF_API_TOKEN")
if not HF_API_TOKEN:
    st.error("❌ HF_API_TOKEN missing. Add it to .env or environment variables.")
    st.stop()

st.set_page_config(page_title="HuggingFace LLM Chat", layout="wide")

def initialize_session_state():
    if "chat_sessions" not in st.session_state:
        st.session_state.chat_sessions = {}
    if "session_titles" not in st.session_state:
        st.session_state.session_titles = {}
    if "active_session" not in st.session_state:
        sid = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        st.session_state.active_session = sid
        st.session_state.chat_sessions[sid] = []
        st.session_state.session_titles[sid] = "New Chat"
    if "custom_prompt_templates" not in st.session_state:
        st.session_state.custom_prompt_templates = {}
    if "model_selected" not in st.session_state or st.session_state.model_selected not in constants.MODEL_OPTIONS:
        st.session_state.model_selected = list(constants.MODEL_OPTIONS.keys())[0]
    if "compared_models" not in st.session_state:
        st.session_state.compared_models = []
    if "compare_mode" not in st.session_state:
        st.session_state.compare_mode = False
    if "streaming" not in st.session_state:
        st.session_state.streaming = False
    if "max_output_tokens" not in st.session_state:
        st.session_state.max_output_tokens = 1200
    if "temperature" not in st.session_state:
        st.session_state.temperature = 0.7

initialize_session_state()

# Render sidebar sections
sidebar_settings.render()
prompt_template.render()
session_manager.render()
export_tools.render()
theme_toggle.render()

# Load or initialize chat history and state
history = st.session_state.chat_sessions[st.session_state.active_session]

# Show previous conversation and chat interface
chat_ui.render_chat()
