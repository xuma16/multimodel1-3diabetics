import html
from datetime import datetime

import streamlit as st

import Router  # Uses the router instead of loading models directly
import styles

MODEL_LABEL = {
    "greetings": "🗣️ Greetings model",
    "diabetes": "🩺 Diabetes model",
}

SUGGESTIONS = [
    "What is diabetes?",
    "What causes diabetes?",
    "What should I eat?",
    "Dalili za kisukari ni zipi?",
]


@st.cache_resource(show_spinner="Loading models…")
def _load_models():
    return Router.load_models()


def _ask(question: str):
    question = question.strip()
    if not question:
        return
    try:
        response, model_used = Router.predict(question)
    except Exception as e:
        st.error(f"Prediction error: {e}")
        return
    st.session_state.chat_history.append(
        {
            "user": question,
            "bot": str(response),
            "time": datetime.now().strftime("%H:%M"),
            "model": model_used,
        }
    )


def _queue(question: str):
    st.session_state.pending_question = question


def show():
    styles.hero(
        "Chat assistant",
        "Ask me about diabetes",
        "Niulize kuhusu kisukari — type your question in English or Kiswahili.",
    )

    # ---------------- Load Models via Router ----------------
    try:
        _load_models()
    except Exception as e:
        st.error(f"❌ Error loading models: {e}")
        st.stop()

    # ---------------- Session State ----------------
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    # ---------------- User Input ----------------
    typed = st.chat_input("Ask a question / Uliza swali…")
    question = typed or st.session_state.pop("pending_question", None)
    if question:
        _ask(question)

    history = st.session_state.chat_history

    # ---------------- Empty state ----------------
    if not history:
        st.markdown('<div class="section-label">Try asking</div>', unsafe_allow_html=True)
        cols = st.columns(2)
        for i, s in enumerate(SUGGESTIONS):
            cols[i % 2].button(
                s, key=f"suggest_{i}", on_click=_queue, args=(s,), use_container_width=True
            )

    # ---------------- Chat Display ----------------
    for chat in history:
        with st.chat_message("user", avatar="🧑"):
            st.markdown(html.escape(chat["user"]))
            st.markdown(f'<p class="msg-meta">You · {chat["time"]}</p>', unsafe_allow_html=True)
        with st.chat_message("assistant", avatar="🩺"):
            st.markdown(html.escape(chat["bot"]))
            label = MODEL_LABEL.get(chat["model"], "🤖 Model")
            st.markdown(
                f'<p class="msg-meta">{label} · {chat["time"]}</p>', unsafe_allow_html=True
            )

    if history:
        if st.button("🗑️  Clear chat"):
            st.session_state.chat_history = []
            st.rerun()

    styles.disclaimer()
