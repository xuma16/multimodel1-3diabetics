import streamlit as st

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

html, body, [class*="st-"], .stMarkdown, button, input, textarea {
    font-family: 'Plus Jakarta Sans', sans-serif;
}
/* keep Streamlit's icon font working */
[data-testid="stIconMaterial"], .material-symbols-rounded {
    font-family: 'Material Symbols Rounded' !important;
}
h1, h2, h3, .hero-title, .brand-name { font-family: 'Fraunces', serif !important; }

.stApp {
    background:
        radial-gradient(900px 420px at 100% -10%, rgba(15,118,110,.13), transparent 60%),
        radial-gradient(700px 380px at -10% 110%, rgba(234,138,74,.12), transparent 60%),
        #F6F4EE;
}
.block-container { padding-top: 3.6rem; padding-bottom: 6rem; max-width: 780px; }
header[data-testid="stHeader"] { background: transparent; }

/* ---------- Sidebar ---------- */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0B4F4A 0%, #0F766E 100%);
}
section[data-testid="stSidebar"] * { color: #F1F8F6; }
.brand { display:flex; align-items:center; gap:12px; margin: 4px 0 22px; }
.brand-icon {
    width:46px; height:46px; border-radius:14px; display:grid; place-items:center;
    background: rgba(255,255,255,.14); font-size:24px;
}
.brand-name { font-size: 1.25rem; font-weight:700; line-height:1.1; }
.brand-sub { font-size:.78rem; opacity:.75; }
section[data-testid="stSidebar"] div[role="radiogroup"] { gap: 8px; width: 100%; }
section[data-testid="stSidebar"] div[role="radiogroup"] > div { width: 100%; }
section[data-testid="stSidebar"] div[role="radiogroup"] label {
    width:100%; padding: 11px 14px; border-radius: 12px;
    background: rgba(255,255,255,.07); border: 1px solid rgba(255,255,255,.10);
    transition: background .15s ease;
}
section[data-testid="stSidebar"] div[role="radiogroup"] label:hover { background: rgba(255,255,255,.14); }
section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {
    background: #F6F4EE; border-color: #F6F4EE;
}
section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) * {
    color: #0B4F4A; font-weight: 600;
}
section[data-testid="stSidebar"] div[role="radiogroup"] label > div:first-child:not(:has([data-testid="stMarkdownContainer"])),
section[data-testid="stSidebar"] div[role="radiogroup"] label > div > div:first-child:not([data-testid="stMarkdownContainer"]) {
    display:none;
}
.side-note {
    margin-top: 26px; padding: 12px 14px; border-radius: 12px; font-size:.8rem; line-height:1.45;
    background: rgba(0,0,0,.16);
}

/* ---------- Hero ---------- */
.hero {
    border-radius: 22px; padding: 28px 30px; margin-bottom: 22px; color: #fff;
    background: linear-gradient(135deg, #0B4F4A 0%, #0F766E 55%, #2A9D8F 100%);
    box-shadow: 0 18px 40px -22px rgba(11,79,74,.75);
    position: relative; overflow: hidden;
}
.hero::after {
    content:""; position:absolute; right:-60px; top:-60px; width:220px; height:220px;
    border-radius:50%; background: rgba(255,255,255,.08);
}
.hero-tag {
    display:inline-block; font-size:.72rem; letter-spacing:.08em; text-transform:uppercase;
    padding: 5px 11px; border-radius: 999px; background: rgba(255,255,255,.16); margin-bottom: 12px;
}
.hero-title { font-size: 2rem; font-weight: 700; line-height: 1.15; margin: 0 0 8px; color:#fff; }
.hero-sub { font-size: 1rem; opacity: .9; margin: 0; }

.section-label {
    font-size:.78rem; font-weight:700; letter-spacing:.08em; text-transform:uppercase;
    color:#5C746F; margin: 6px 0 10px;
}

/* ---------- Buttons ---------- */
.stButton > button, .stFormSubmitButton > button {
    border-radius: 12px; border: 1px solid #D9E3DF; background:#fff; color:#16302B;
    font-weight: 600; padding: .55rem 1rem; transition: all .15s ease;
}
.stButton > button:hover, .stFormSubmitButton > button:hover {
    border-color:#0F766E; color:#0F766E; transform: translateY(-1px);
    box-shadow: 0 8px 18px -12px rgba(15,118,110,.7);
}
.stButton > button[kind^="primary"], .stFormSubmitButton > button[kind^="primary"] {
    background: linear-gradient(135deg, #0F766E, #2A9D8F); border:none; padding: .7rem 1rem;
}
.stButton > button[kind^="primary"], .stButton > button[kind^="primary"] *,
.stFormSubmitButton > button[kind^="primary"], .stFormSubmitButton > button[kind^="primary"] * {
    color:#fff !important;
}

/* ---------- Chat ---------- */
[data-testid="stChatMessage"] {
    background:#fff; border:1px solid #E4EAE6; border-radius: 18px; padding: 14px 16px 26px;
    box-shadow: 0 6px 18px -16px rgba(22,48,43,.5); margin-bottom: 10px;
}
[data-testid="stChatMessage"]:has([aria-label="Chat message from user"]) {
    background:#E3F2EF; border-color:#CFE6E1;
}
[data-testid="stChatMessage"] {
    width: fit-content; max-width: 86%; gap: 10px;
    border-bottom-left-radius: 6px; margin-right: auto;
}
[data-testid="stChatMessage"]:has([aria-label="Chat message from user"]) {
    flex-direction: row-reverse; margin-left: auto; margin-right: 0;
    border-bottom-left-radius: 18px; border-bottom-right-radius: 6px;
}
[data-testid="stChatMessage"] p { overflow-wrap: anywhere; }
p.msg-meta { font-size:.72rem; color:#6B827D; margin: 0; }
[data-testid="stChatInput"] { border-radius: 16px; }

/* ---------- Forms & cards ---------- */
[data-testid="stForm"] {
    background:#fff; border:1px solid #E4EAE6; border-radius: 20px; padding: 24px 24px 18px;
    box-shadow: 0 14px 34px -26px rgba(22,48,43,.6);
}
.result {
    border-radius: 20px; padding: 22px 24px; margin-top: 18px; border:1px solid;
}
.result h3 { margin:0 0 6px; font-size:1.35rem; }
.result p { margin:0; }
.result.ok   { background:#E6F4EC; border-color:#B9DFC8; color:#14532D; }
.result.warn { background:#FDECE3; border-color:#F5C6AB; color:#8A3412; }
.result h3 { color: inherit !important; }
.meter { height:10px; border-radius:999px; background: rgba(0,0,0,.08); margin-top:14px; overflow:hidden; }
.meter > span { display:block; height:100%; border-radius:999px; background: currentColor; }
.meter-label { font-size:.8rem; margin-top:6px; opacity:.85; }

.disclaimer {
    text-align:center; font-size:.82rem; color:#6B827D; margin-top: 26px;
}

/* ---------- Top menu (phones only) ---------- */
.st-key-mobile_nav { display: none; }

/* ---------- Phones ---------- */
@media (max-width: 768px) {
    header[data-testid="stHeader"] { background: #F3F2EC; }
    .st-key-mobile_nav { display: block; margin-bottom: 4px; }
    .st-key-mobile_nav, .st-key-mobile_nav [data-testid="stElementContainer"], .st-key-mobile_nav .stRadio,
    .st-key-mobile_nav [data-testid="stRadio"] > div { width: 100% !important; max-width: 100% !important; }
    .st-key-mobile_nav div[role="radiogroup"] {
        display: grid; grid-template-columns: 1fr 1fr; gap: 6px; width: 100%;
        background: #fff; border: 1px solid #E4EAE6; border-radius: 16px; padding: 5px;
    }
    .st-key-mobile_nav div[role="radiogroup"] > div { width: 100%; }
    .st-key-mobile_nav div[role="radiogroup"] label {
        width: 100%; min-height: 44px; margin: 0; padding: 8px 6px; border-radius: 12px;
        justify-content: center; text-align: center;
    }
    .st-key-mobile_nav div[role="radiogroup"] label > div { width: 100%; justify-content: center; }
    .st-key-mobile_nav div[role="radiogroup"] label p { text-align: center; width: 100%; }
    .st-key-mobile_nav div[role="radiogroup"] label p { font-weight: 600; font-size: .92rem; color: #48625D; }
    .st-key-mobile_nav div[role="radiogroup"] label:has(input:checked) {
        background: linear-gradient(135deg, #0F766E, #2A9D8F);
    }
    .st-key-mobile_nav div[role="radiogroup"] label:has(input:checked) p { color: #fff; }
    .st-key-mobile_nav div[role="radiogroup"] label > div:first-child:not(:has([data-testid="stMarkdownContainer"])),
    .st-key-mobile_nav div[role="radiogroup"] label > div > div:first-child:not([data-testid="stMarkdownContainer"]) {
        display: none;
    }

    .block-container { padding: 4.4rem .9rem 7rem; }
    .hero { border-radius: 18px; padding: 16px 18px; margin-bottom: 14px; }
    .hero::after { width: 140px; height: 140px; right: -50px; top: -50px; }
    .hero-tag { font-size: .66rem; margin-bottom: 8px; }
    .hero-title { font-size: 1.4rem; margin-bottom: 4px; }
    .hero-sub { font-size: .88rem; line-height: 1.4; }

    /* bigger tap targets, and 16px text so iPhones do not zoom in on focus */
    .stButton > button, .stFormSubmitButton > button { min-height: 46px; }
    input, textarea, [data-testid="stChatInput"] textarea { font-size: 16px !important; }
    [data-testid="stNumberInput"] input { min-height: 46px; }
    /* two fields per row, typed with the number keyboard */
    [data-testid="stForm"] [data-testid="stHorizontalBlock"] { flex-wrap: nowrap; gap: 12px; }
    [data-testid="stForm"] [data-testid="stColumn"] { min-width: 0 !important; width: 50% !important; flex: 1 1 0 !important; }
    [data-testid="stNumberInput"] button { display: none; }
    [data-testid="InputInstructions"] { display: none; }

    [data-testid="stChatMessage"] { max-width: 92%; padding: 11px 13px 24px; gap: 8px; }
    [data-testid="stForm"] { padding: 16px 14px 12px; border-radius: 18px; }
    .result { padding: 18px 16px; border-radius: 18px; }
    .result h3 { font-size: 1.15rem; }
    .disclaimer { font-size: .76rem; margin-top: 18px; }

    section[data-testid="stSidebar"] div[role="radiogroup"] label { padding: 14px; }
}
</style>
"""


def inject():
    st.markdown(CSS, unsafe_allow_html=True)


def hero(tag: str, title: str, subtitle: str):
    st.markdown(
        f"""
        <div class="hero">
            <span class="hero-tag">{tag}</span>
            <div class="hero-title">{title}</div>
            <p class="hero-sub">{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def disclaimer():
    st.markdown(
        '<div class="disclaimer">⚠️ For education only — always consult a doctor. '
        "<br>Kwa elimu tu — wasiliana na daktari.</div>",
        unsafe_allow_html=True,
    )
