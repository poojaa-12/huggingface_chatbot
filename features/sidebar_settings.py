import streamlit as st
from config.constants import MODEL_OPTIONS

def render():
    st.sidebar.header("⚙️ Settings")

    st.session_state.primary_model = st.sidebar.selectbox(
        "Primary Model",
        MODEL_OPTIONS,
        format_func=lambda x: MODEL_OPTIONS.get(x, x),
        index=0
    )

    st.session_state.compare_mode = st.sidebar.toggle("🆚 Compare Two Models", value=False)

    if st.session_state.compare_mode:
        remaining = [m for m in MODEL_OPTIONS if m != st.session_state.primary_model]
        compare_model = st.sidebar.selectbox(
            "Compare With",
            remaining,
            format_func=lambda x: MODEL_OPTIONS.get(x, x)
        )
        # ✅ Set as a list for compatibility with chat_ui.py
        st.session_state.compared_models = [compare_model]
    else:
        st.session_state.compared_models = []

    st.session_state.temperature = st.sidebar.slider("Temperature", 0.0, 1.0, 0.7, 0.05)
    st.session_state.max_output_tokens = st.sidebar.slider("Max Tokens", 100, 2048, 512, 50)
