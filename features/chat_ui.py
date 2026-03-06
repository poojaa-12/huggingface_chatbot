import streamlit as st
import time
from utils.llm_client import run_chat_completion
from config import constants

def render_chat():
    sid = st.session_state.active_session
    history = st.session_state.chat_sessions[sid]

    # Show previous messages
    for msg in history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # User input with unique key
    user_input = st.chat_input("Ask anything...", key="chat_input")

    if user_input:
        history.append({"role": "user", "content": user_input})

        # Update session title on first message
        if len(history) == 1:
            short_title = user_input.strip()[:30] + ("…" if len(user_input) > 30 else "")
            st.session_state.session_titles[sid] = short_title

        with st.chat_message("user"):
            st.markdown(user_input)

        base_system_prompt = """
You are a helpful assistant.

Only answer based strictly on the user's current message.
If the user asks for code, provide it clearly; otherwise answer directly.
If you lack info, say: "I don't have enough info."
Never hallucinate; stick to facts or admit uncertainty.
""".strip()

        # Get any custom prompt for this session
        custom_prompt = st.session_state.custom_prompt_templates.get(sid, "")
        full_system_prompt = f"{base_system_prompt}\n\n{custom_prompt.strip()}" if custom_prompt else base_system_prompt

        # Prepare messages list as per HF chat completion format
        messages = [
            {"role": "system", "content": full_system_prompt},
            {"role": "user", "content": user_input}
        ]

        try:
            t0 = time.time()
            if not st.session_state.compare_mode:
                output = run_chat_completion(
                    model_name=st.session_state.model_selected,
                    messages=messages
                )

                with st.chat_message("assistant"):
                    st.markdown(output)

                st.success(f"✅ Response in {round(time.time() - t0, 2)}s")
                history.append({"role": "assistant", "content": output})

            else:
                models = [st.session_state.model_selected] + st.session_state.compared_models
                cols = st.columns(len(models))
                answers = {}

                with st.spinner("Comparing models..."):
                    for i, model in enumerate(models):
                        out = run_chat_completion(
                            model_name=model,
                            messages=messages
                        )
                        answers[model] = out
                        with cols[i]:
                            st.markdown(f"### 🤖 {constants.MODEL_OPTIONS.get(model, model)}")
                            st.markdown(out)

                st.success(f"✅ Compared {len(models)} models in {round(time.time() - t0, 2)}s")
                history.append({"role": "assistant", "content": answers[st.session_state.model_selected]})

        except Exception as e:
            st.error(f"❌ Error: {e}")
