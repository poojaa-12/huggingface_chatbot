import streamlit as st
import time

def simulate_streaming_output(text):
    with st.chat_message("assistant"):
        ph = st.empty()
        out = ""
        for word in text.split():
            out += word + " "
            ph.markdown(out + "▌")
            time.sleep(0.03)
        ph.markdown(out)
