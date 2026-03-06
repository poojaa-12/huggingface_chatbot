import streamlit as st

def render():
    st.sidebar.markdown("---")
    if "dark_mode" not in st.session_state:
        st.session_state.dark_mode = False

    toggle = st.sidebar.toggle("🌓 Dark Mode", value=st.session_state.dark_mode)
    st.session_state.dark_mode = toggle

    if toggle:
        try:
            with open("styles/dark_mode.css") as f:
                css = f.read()
            st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
        except FileNotFoundError:
            st.sidebar.error("dark_mode.css file not found in styles/")
