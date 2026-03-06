import streamlit as st

def render():
    st.sidebar.markdown("---")
    st.sidebar.subheader("🧾 Custom Prompt Template")

    if "custom_prompt" not in st.session_state:
        st.session_state.custom_prompt = ""

    inp = st.sidebar.text_area("Enter system prompt", value=st.session_state.custom_prompt)
    
    if st.sidebar.button("✅ Apply Prompt Template"):
        st.session_state.custom_prompt = inp.strip()
        st.sidebar.success("Prompt saved.")
    
    if st.sidebar.button("🗑️ Clear Prompt Template"):
        st.session_state.custom_prompt = ""
        st.sidebar.info("Prompt cleared.")
