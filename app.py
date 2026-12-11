import streamlit as st

st.set_page_config(page_title="Diabetes Assistant", page_icon="🩺", layout="centered")

import styles
import AskAboutDiabets, MeasureYourDiabets

styles.inject()

PAGES = {
    "💬  Ask About Diabetes": AskAboutDiabets.show,
    "📊  Measure Your Diabetes": MeasureYourDiabets.show,
}

SHORT = {"💬  Ask About Diabetes": "💬 Chat", "📊  Measure Your Diabetes": "📊 Risk check"}

# One selected page shared by the side menu (desktop) and the top menu (phones)
if st.session_state.get("page") not in PAGES:
    st.session_state.page = next(iter(PAGES))


def _pick(key):
    st.session_state.page = st.session_state[key]


with st.sidebar:
    st.markdown(
        """
        <div class="brand">
            <div class="brand-icon">🩺</div>
            <div>
                <div class="brand-name">Diabetes Assistant</div>
                <div class="brand-sub">English · Kiswahili</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.session_state.nav_side = st.session_state.page
    st.radio(
        "Navigate", list(PAGES), key="nav_side", on_change=_pick, args=("nav_side",),
        label_visibility="collapsed",
    )
    st.markdown(
        '<div class="side-note">This tool gives general information and an estimate only. '
        "It does not replace a medical check-up.</div>",
        unsafe_allow_html=True,
    )

with st.container(key="mobile_nav"):
    st.session_state.nav_top = st.session_state.page
    st.radio(
        "Menu", list(PAGES), key="nav_top", on_change=_pick, args=("nav_top",),
        format_func=SHORT.get, horizontal=True, label_visibility="collapsed",
    )

PAGES[st.session_state.page]()
