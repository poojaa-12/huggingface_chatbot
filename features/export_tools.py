import streamlit as st
import json

def render():
    st.sidebar.markdown("---")
    st.sidebar.subheader("📤 Export Chat")
    
    sid = st.session_state.active_session
    history = st.session_state.chat_sessions.get(sid, [])

    if not history:
        st.sidebar.info("No messages in this chat yet.")
        return

    # Export .txt
    text_data = "\n\n".join(f"{m['role'].capitalize()}: {m['content']}" for m in history)
    st.sidebar.download_button(
        label="⬇️ Download as .txt",
        data=text_data,
        file_name=f"chat_{sid}.txt",
        mime="text/plain"
    )

    # Export .json
    json_data = json.dumps(history, indent=2)
    st.sidebar.download_button(
        label="⬇️ Download as .json",
        data=json_data,
        file_name=f"chat_{sid}.json",
        mime="application/json"
    )
