import os

import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq


load_dotenv()

st.set_page_config(
    page_title="Your Personal Assistant",
    page_icon="💬",
    layout="wide",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Fraunces:opsz,wght@9..144,500;9..144,600&display=swap');

    :root {
        --ink: #1d2b25;
        --muted: #64736a;
        --paper: #f3f6f1;
        --line: #dce5dc;
        --forest: #173f34;
        --leaf: #d9f36a;
        --coral: #e87961;
    }

    .stApp {
        background: var(--paper);
        color: var(--ink);
        font-family: 'DM Sans', sans-serif;
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    [data-testid="stMainBlockContainer"] {
        max-width: 1160px;
        padding-top: 2rem;
        padding-bottom: 5rem;
    }

    [data-testid="stSidebar"] {
        background: #eaf0e9;
        border-right: 1px solid var(--line);
    }

    [data-testid="stSidebar"] [data-testid="stSidebarContent"] {
        padding-top: 1.8rem;
    }

    h1, h2, h3 {
        color: var(--ink);
        font-family: 'Fraunces', Georgia, serif;
        font-weight: 500;
        letter-spacing: 0;
    }

    .hero {
        position: relative;
        display: flex;
        min-height: 220px;
        align-items: center;
        justify-content: space-between;
        overflow: hidden;
        padding: 2.2rem 2.6rem;
        background: var(--forest);
        color: #f5f7ed;
        border-radius: 8px;
    }

    .hero::after {
        position: absolute;
        inset: 0 0 0 48%;
        background-image: radial-gradient(rgba(245, 247, 237, 0.2) 1px, transparent 1px);
        background-size: 17px 17px;
        content: '';
        mask-image: linear-gradient(90deg, transparent, #000 65%);
        pointer-events: none;
    }

    .hero-copy, .hero-art {
        position: relative;
        z-index: 1;
    }

    .hero-eyebrow, .section-kicker, .side-kicker {
        color: var(--leaf);
        font-family: 'DM Sans', sans-serif;
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.08em;
        text-transform: uppercase;
    }

    .hero h1 {
        margin: 0.55rem 0 0.3rem;
        color: #f5f7ed;
        font-size: clamp(2.2rem, 5vw, 3.2rem);
        line-height: 1.08;
    }

    .hero p {
        margin: 0;
        color: #d1ded3;
        font-size: 1rem;
    }

    .hero-art {
        display: flex;
        width: 210px;
        height: 118px;
        align-items: center;
        justify-content: center;
        gap: 8px;
        margin-right: 1.5rem;
        border: 1px solid rgba(245, 247, 237, 0.25);
        border-radius: 6px;
        background: rgba(245, 247, 237, 0.04);
        transform: rotate(-4deg);
    }

    .hero-art span {
        width: 8px;
        border-radius: 4px;
        background: var(--leaf);
    }

    .hero-art span:nth-child(1), .hero-art span:nth-child(7) { height: 22px; }
    .hero-art span:nth-child(2), .hero-art span:nth-child(6) { height: 44px; }
    .hero-art span:nth-child(3), .hero-art span:nth-child(5) { height: 68px; }
    .hero-art span:nth-child(4) { height: 88px; background: var(--coral); }

    .section-kicker {
        margin: 1.8rem 0 0.35rem;
        color: #39705b;
    }

    .welcome-title {
        margin: 0 0 0.25rem;
        color: var(--ink);
        font-family: 'Fraunces', Georgia, serif;
        font-size: 1.55rem;
    }

    .welcome-copy, .starter-copy {
        color: var(--muted);
        font-size: 0.92rem;
    }

    .starter-card {
        min-height: 132px;
        margin-top: 0.4rem;
        padding: 1rem 1rem 0.8rem;
        border: 1px solid var(--line);
        border-top: 3px solid var(--coral);
        border-radius: 6px;
        background: #fbfcf9;
    }

    .starter-card strong {
        display: block;
        margin-bottom: 0.4rem;
        color: var(--ink);
        font-size: 1rem;
    }

    .starter-card span {
        color: var(--muted);
        font-size: 0.84rem;
        line-height: 1.45;
    }

    .stButton > button {
        min-height: 2.6rem;
        border: 1px solid #c8d6ca;
        border-radius: 6px;
        background: #fbfcf9;
        color: var(--forest);
        font-weight: 600;
    }

    .stButton > button:hover {
        border-color: var(--forest);
        background: #e4eee5;
        color: var(--forest);
    }

    [data-testid="stChatMessage"] {
        border: 1px solid var(--line);
        border-radius: 6px;
        background: #fbfcf9;
    }

    [data-testid="stChatInput"] {
        border-color: #b7c8bb;
        border-radius: 8px;
        background: #fbfcf9;
    }

    [data-testid="stChatInput"]:focus-within {
        border-color: #39705b;
        box-shadow: 0 0 0 1px #39705b;
    }

    .sidebar-brand {
        margin-bottom: 1.5rem;
        color: var(--forest);
        font-family: 'Fraunces', Georgia, serif;
        font-size: 1.35rem;
    }

    .sidebar-brand span {
        color: var(--coral);
    }

    @media (max-width: 700px) {
        [data-testid="stMainBlockContainer"] {
            padding: 1rem 1rem 4rem;
        }

        .hero {
            min-height: 190px;
            padding: 1.5rem;
        }

        .hero-art {
            width: 96px;
            height: 72px;
            gap: 5px;
            margin-right: 0;
        }

        .hero-art span { width: 5px; }
        .hero-art span:nth-child(1), .hero-art span:nth-child(7) { height: 14px; }
        .hero-art span:nth-child(2), .hero-art span:nth-child(6) { height: 28px; }
        .hero-art span:nth-child(3), .hero-art span:nth-child(5) { height: 42px; }
        .hero-art span:nth-child(4) { height: 56px; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None

model_options = {
    "Quick · GPT-OSS 20B": "openai/gpt-oss-20b",
    "Deep · GPT-OSS 120B": "openai/gpt-oss-120b",
}
api_key_configured = bool(os.getenv("GROQ_API_KEY"))

with st.sidebar:
    st.markdown('<div class="sidebar-brand">Assistant<span> / </span>Desk</div>', unsafe_allow_html=True)

    if st.button("＋  New conversation", type="primary", use_container_width=True):
        st.session_state.chat_history = []
        st.session_state.pending_prompt = None
        st.rerun()

    st.divider()
    st.markdown('<div class="side-kicker">RESPONSE SETTINGS</div>', unsafe_allow_html=True)
    selected_model_label = st.selectbox("Model", list(model_options))
    temperature = st.slider("Creativity", 0.0, 1.0, 0.3, 0.1)

    st.divider()
    if api_key_configured:
        st.success("Groq connected", icon="🟢")
    else:
        st.warning("Add GROQ_API_KEY to your .env file to start chatting.", icon="⚠️")
    st.caption(f"Using {model_options[selected_model_label]}")

st.markdown(
    """
    <section class="hero">
      <div class="hero-copy">
        <div class="hero-eyebrow">A THOUGHTFUL SPACE TO THINK</div>
        <h1>Your Personal Assistant</h1>
        <p>Bring a question, a half-formed idea, or a task to untangle.</p>
      </div>
      <div class="hero-art" aria-hidden="true">
        <span></span><span></span><span></span><span></span><span></span><span></span><span></span>
      </div>
    </section>
    """,
    unsafe_allow_html=True,
)

for message in st.session_state.chat_history:
    avatar = "✳️" if message["role"] == "assistant" else "🧑"
    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])

if not st.session_state.chat_history:
    st.markdown('<div class="section-kicker">A GOOD PLACE TO BEGIN</div>', unsafe_allow_html=True)
    st.markdown('<div class="welcome-title">What are we working on?</div>', unsafe_allow_html=True)
    st.markdown('<div class="welcome-copy">Choose a starting point, or ask in your own words.</div>', unsafe_allow_html=True)

    starters = [
        ("Find some focus", "Turn a crowded to-do list into a realistic plan.", "Help me make a realistic plan for my day. Ask what you need to know first."),
        ("Shape an idea", "Explore a thought and find the useful next question.", "Help me develop an idea. Ask me a few questions to understand it first."),
        ("Write it clearly", "Draft a note that sounds natural and gets to the point.", "Help me write a clear, friendly message. Ask me who it is for and what I need to say."),
    ]
    starter_columns = st.columns(3, gap="small")
    for index, (title, description, prompt) in enumerate(starters):
        with starter_columns[index]:
            st.markdown(
                f'<div class="starter-card"><strong>{title}</strong><span>{description}</span></div>',
                unsafe_allow_html=True,
            )
            if st.button("Start here  →", key=f"starter_{index}", use_container_width=True):
                st.session_state.pending_prompt = prompt
                st.rerun()

user_prompt = st.chat_input("Ask anything or describe what you need…", disabled=not api_key_configured)
prompt_to_send = st.session_state.pending_prompt or user_prompt
st.session_state.pending_prompt = None

if prompt_to_send and api_key_configured:
    with st.chat_message("user", avatar="🧑"):
        st.markdown(prompt_to_send)
    st.session_state.chat_history.append({"role": "user", "content": prompt_to_send})

    try:
        llm = ChatGroq(
            model=model_options[selected_model_label],
            temperature=temperature,
        )
        with st.spinner("Thinking it through…"):
            response = llm.invoke(
                input=[
                    {"role": "system", "content": "You are a helpful assistant"},
                    *st.session_state.chat_history,
                ]
            )
        assistant_response = response.content
        st.session_state.chat_history.append({"role": "assistant", "content": assistant_response})
        with st.chat_message("assistant", avatar="✳️"):
            st.markdown(assistant_response)
    except Exception as error:
        st.error("I couldn't get a reply. Check your connection, Groq API key, or selected model.")
        with st.expander("Technical details"):
            st.code(f"{type(error).__name__}: {error}")
