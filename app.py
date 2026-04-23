"""
Streamlit App - Unified AI Assistant
Three features in one: Email, News Research, Trading Analysis
"""

import streamlit as st
from dotenv import load_dotenv
import os

# Load environment at module level
load_dotenv()

# Page configuration - must be first Streamlit command
st.set_page_config(
    page_title="Unified AI Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Custom CSS ──────────────────────────────────────────────────────────────
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* Hide default Streamlit menu/footer */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Main background */
    .stApp {
        background: linear-gradient(135deg, #0f0f1a 0%, #1a1a2e 50%, #16213e 100%);
        min-height: 100vh;
    }

    /* Main header */
    .main-header {
        font-size: 2.8rem;
        font-weight: 700;
        background: linear-gradient(90deg, #60a5fa, #a78bfa, #34d399);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-align: center;
        margin-bottom: 0.3rem;
        line-height: 1.2;
    }
    .sub-header {
        font-size: 1.05rem;
        color: #94a3b8;
        text-align: center;
        margin-bottom: 2rem;
        letter-spacing: 0.05em;
    }

    /* Feature badges */
    .badge-row {
        display: flex;
        justify-content: center;
        gap: 12px;
        margin-bottom: 1.5rem;
        flex-wrap: wrap;
    }
    .badge {
        background: rgba(255,255,255,0.07);
        border: 1px solid rgba(255,255,255,0.12);
        border-radius: 20px;
        padding: 6px 16px;
        font-size: 0.85rem;
        color: #cbd5e1;
        backdrop-filter: blur(10px);
    }

    /* Response box */
    .response-box {
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(96, 165, 250, 0.3);
        border-left: 4px solid #60a5fa;
        border-radius: 12px;
        padding: 1.5rem 2rem;
        margin-top: 1rem;
        color: #e2e8f0;
        line-height: 1.8;
    }

    /* Metric cards */
    [data-testid="metric-container"] {
        background: rgba(255,255,255,0.06);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 10px;
        padding: 0.5rem 1rem;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: rgba(15, 15, 26, 0.95) !important;
        border-right: 1px solid rgba(255,255,255,0.08) !important;
    }
    [data-testid="stSidebar"] * {
        color: #cbd5e1 !important;
    }

    /* Text area */
    textarea {
        background: rgba(255,255,255,0.06) !important;
        border: 1px solid rgba(255,255,255,0.15) !important;
        border-radius: 10px !important;
        color: #f1f5f9 !important;
        font-size: 1rem !important;
    }
    textarea:focus {
        border-color: #60a5fa !important;
        box-shadow: 0 0 0 2px rgba(96, 165, 250, 0.2) !important;
    }

    /* Primary button */
    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #3b82f6, #8b5cf6) !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
        padding: 0.65rem 2rem !important;
        transition: all 0.2s ease !important;
        box-shadow: 0 4px 15px rgba(59, 130, 246, 0.3) !important;
    }
    .stButton > button[kind="primary"]:hover {
        transform: translateY(-1px) !important;
        box-shadow: 0 6px 20px rgba(59, 130, 246, 0.5) !important;
    }

    /* Selectbox */
    [data-testid="stSelectbox"] > div > div {
        background: rgba(255,255,255,0.06) !important;
        border: 1px solid rgba(255,255,255,0.15) !important;
        border-radius: 8px !important;
        color: #f1f5f9 !important;
    }

    /* Expander */
    [data-testid="stExpander"] {
        background: rgba(255,255,255,0.04) !important;
        border: 1px solid rgba(255,255,255,0.08) !important;
        border-radius: 10px !important;
    }

    /* Success/error messages */
    .stSuccess, .stAlert {
        border-radius: 10px !important;
    }

    /* Spinner */
    .stSpinner > div {
        border-top-color: #60a5fa !important;
    }

    /* Divider */
    hr {
        border-color: rgba(255,255,255,0.08) !important;
    }
    </style>
""", unsafe_allow_html=True)

# ── Session state ───────────────────────────────────────────────────────────
if 'responses' not in st.session_state:
    st.session_state.responses = []

# ── Header ──────────────────────────────────────────────────────────────────
st.markdown('<h1 class="main-header">🤖 Unified AI Assistant</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Powered by CrewAI &amp; Gemini 2.0 Flash</p>', unsafe_allow_html=True)
st.markdown("""
<div class="badge-row">
  <span class="badge">📧 Email Assistant</span>
  <span class="badge">📰 News Research</span>
  <span class="badge">📈 Trading Analysis</span>
  <span class="badge">🔍 Auto-Detect</span>
</div>
""", unsafe_allow_html=True)

# ── Sidebar ─────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ⚙️ Settings")
    st.markdown("---")

    request_type = st.selectbox(
        "Request Type",
        ["Auto-Detect", "Email Assistant", "News Research", "Trading Analysis", "General"],
        help="Choose the type of assistance, or let the AI auto-detect from your input"
    )

    type_mapping = {
        "Auto-Detect": "auto",
        "Email Assistant": "email",
        "News Research": "news",
        "Trading Analysis": "trading",
        "General": "general"
    }
    selected_type = type_mapping[request_type]

    st.markdown("---")

    with st.expander("📚 Capabilities", expanded=True):
        st.markdown("""
**📧 Email Assistant**
Analyze email intent & tone, then generate a professional reply.

**📰 News Research**
Search the web for latest tech trends, AI news, market insights.

**📈 Trading Analysis**
Fetch live stock data via Yahoo Finance and provide Buy/Sell/Hold advice.
        """)

    st.markdown("---")
    st.markdown(
        "<small style='color:#64748b;'>CrewAI · Gemini 2.0 Flash<br>Yahoo Finance · Serper API</small>",
        unsafe_allow_html=True
    )

# ── Main content ─────────────────────────────────────────────────────────────
left_col, right_col = st.columns([3, 1])

with right_col:
    st.metric("Model", "Gemini-1.5-flash")
    st.metric("Mode", request_type.split()[0])
    st.metric("Status", "✅ Ready")

with left_col:
    st.subheader("💬 Your Request")

    # Quick examples
    examples = {
        "Select a quick example...": "",
        "📧 Email Reply": "I received an email from a client saying the project is delayed and they are unhappy. Help me draft a professional and empathetic response.",
        "📈 Stock Analysis – AAPL": "Analyze AAPL stock and give me a detailed trading recommendation.",
        "📈 Stock Analysis – TSLA": "Analyze TSLA stock performance and advise whether to buy, sell, or hold.",
        "📰 AI News": "What are the latest developments in AI agents and large language models?",
        "📰 Quantum Computing": "What are the latest breakthroughs in quantum computing in 2024?",
    }

    example_choice = st.selectbox(
        "Quick Examples",
        list(examples.keys()),
        label_visibility="collapsed"
    )

    default_text = examples[example_choice]

    user_input = st.text_area(
        "Enter your request:",
        value=default_text,
        height=140,
        placeholder="Type your question here...\n\nExamples:\n• 'Analyze AAPL stock and give a trading recommendation'\n• 'Help me reply to a client complaint email'\n• 'Latest AI trends in 2024'",
        key="user_input_area"
    )

    # Process button
    _, btn_col, _ = st.columns([1, 2, 1])
    with btn_col:
        process_button = st.button("🚀 Process Request", type="primary", use_container_width=True)

# ── Response area ─────────────────────────────────────────────────────────────
if process_button:
    if not user_input.strip():
        st.warning("⚠️ Please enter a request before processing!")
    else:
        with st.spinner("🔄 AI agents are working on your request..."):
            try:
                from crew import run_crew
                # Normalize type for tasks.py
                type_map = {
                    "Auto-Detect": "auto",
                    "Email Assistant": "email",
                    "News Research": "news",
                    "Trading Analysis": "trading",
                    "General": "general"
                }
                api_type = type_map.get(request_type, "auto")
                response = run_crew(user_input.strip(), api_type)

                st.success("✅ Request processed successfully!")

                st.markdown("### 📝 Response")
                st.markdown(
                    f'<div class="response-box">{response}</div>',
                    unsafe_allow_html=True
                )

                # Save to history
                st.session_state.responses.append({
                    'request_type': request_type,
                    'request': user_input.strip(),
                    'response': response
                })

                # Download button
                _, dl_col, _ = st.columns([1, 2, 1])
                with dl_col:
                    st.download_button(
                        label="📥 Download Response",
                        data=response,
                        file_name=f"ai_response_{selected_type}.txt",
                        mime="text/plain",
                        use_container_width=True
                    )

            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
                if "api" in str(e).lower() or "key" in str(e).lower() or "auth" in str(e).lower():
                    st.info("💡 Make sure your **GEMINI_API_KEY** and **SERPER_API_KEY** are set in the `.env` file.")
                elif "serper" in str(e).lower():
                    st.info("💡 Check your **SERPER_API_KEY** in the `.env` file.")
                else:
                    with st.expander("🔍 Error Details"):
                        st.code(str(e))

# ── Response History ─────────────────────────────────────────────────────────
if st.session_state.responses:
    st.markdown("---")
    with st.expander(f"📜 Response History ({len(st.session_state.responses)} items)", expanded=False):
        for idx, item in enumerate(reversed(st.session_state.responses), 1):
            col_a, col_b = st.columns([1, 5])
            with col_a:
                st.markdown(f"**#{idx}**")
                st.caption(item['request_type'])
            with col_b:
                st.markdown(f"**Request:** {item['request'][:120]}{'...' if len(item['request']) > 120 else ''}")
                st.markdown(f"**Response preview:** {item['response'][:200]}{'...' if len(item['response']) > 200 else ''}")
            st.divider()

    if st.button("🗑️ Clear History", use_container_width=False):
        st.session_state.responses = []
        st.rerun()

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown(
    "<div style='text-align:center;color:#475569;font-size:0.85rem;'>"
    "🤖 Unified AI Assistant · CrewAI · Gemini 2.0 Flash · Yahoo Finance · Serper"
    "</div>",
    unsafe_allow_html=True
)