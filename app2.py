import streamlit as st

from hr_assistant.pipeline import ask, build_hr_assistant
from hr_assistant.logger import get_logger

logger = get_logger(__name__)

# --- Page Config ---
st.set_page_config(
    page_title="HR Policy Assistant",
    page_icon="🏢",
    layout="centered",
    initial_sidebar_state="expanded",
)

# --- Custom CSS for a Clean, Production-Grade UI ---
st.markdown(
    """
    <style>
        /* Clean top spacing and hide default Streamlit header/footer */
        .block-container {
            padding-top: 2rem;
            padding-bottom: 5rem;
            max-width: 780px;
        }
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header[data-testid="stHeader"] {background: transparent;}

        /* Header card styling */
        .app-header {
            padding: 1rem 0 1.25rem 0;
            border-bottom: 1px solid rgba(128, 128, 128, 0.2);
            margin-bottom: 1.5rem;
        }
        .app-title {
            font-size: 1.75rem;
            font-weight: 700;
            margin: 0;
            letter-spacing: -0.02em;
        }
        .app-subtitle {
            font-size: 0.95rem;
            opacity: 0.72;
            margin-top: 0.25rem;
        }

        /* Status badge */
        .status-badge {
            display: inline-block;
            font-size: 0.75rem;
            font-weight: 500;
            padding: 0.2rem 0.6rem;
            border-radius: 999px;
            background-color: rgba(16, 185, 129, 0.12);
            color: #10b981;
            border: 1px solid rgba(16, 185, 129, 0.25);
            margin-bottom: 0.5rem;
        }

        /* Subtle chat bubble polish */
        [data-testid="stChatMessage"] {
            padding: 1rem 1.2rem;
            border-radius: 12px;
            margin-bottom: 0.75rem;
            border: 1px solid rgba(128, 128, 128, 0.12);
        }

        /* Starter prompt buttons */
        div[data-testid="stHorizontalBlock"] button {
            border-radius: 10px;
            border: 1px solid rgba(128, 128, 128, 0.25);
            text-align: left;
            height: 100%;
            padding: 0.65rem 0.9rem;
            font-size: 0.88rem;
            transition: all 0.15s ease-in-out;
        }
        div[data-testid="stHorizontalBlock"] button:hover {
            border-color: #3b82f6;
            color: #3b82f6;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# --- Cached Backend Agent (unchanged) ---
@st.cache_resource(show_spinner="Initializing HR Policy Assistant...")
def get_agent():
    return build_hr_assistant()


agent = get_agent()

# --- Session State ---
if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None

# --- Sidebar ---
with st.sidebar:
    st.markdown("### 🏢 HR Policy Assistant")
    st.caption(
        "Instant answers grounded in the official company HR policy document."
    )
    st.divider()

    st.markdown("**What you can ask about:**")
    st.markdown(
        "- Leave & vacation policies\n"
        "- Remote / hybrid work rules\n"
        "- Benefits, payroll & reimbursements\n"
        "- Code of conduct & onboarding"
    )
    st.divider()

    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.pending_prompt = None
        st.rerun()

    st.caption("Responses are generated from internal policy docs. Verify critical matters with HR.")

# --- Main Header ---
st.markdown(
    """
    <div class="app-header">
        <div class="status-badge">● Assistant Online</div>
        <h1 class="app-title">HR Policy Assistant</h1>
        <div class="app-subtitle">Ask anything about company policies, leave, benefits, or workplace guidelines.</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# --- Empty State: Suggested Questions ---
if not st.session_state.messages:
    st.markdown("**Try asking:**")
    col1, col2 = st.columns(2)

    starters = [
        ("📅 Leave Policy", "How many annual and sick leave days am I entitled to?"),
        ("🏠 Remote Work", "What is the company policy on remote and hybrid work?"),
        ("💳 Reimbursements", "How do I submit an expense or travel reimbursement?"),
        ("⏰ Working Hours", "What are the standard working hours and overtime rules?"),
    ]

    for idx, (label, prompt_text) in enumerate(starters):
        target_col = col1 if idx % 2 == 0 else col2
        with target_col:
            if st.button(f"{label}\n{prompt_text}", key=f"starter_{idx}", use_container_width=True):
                st.session_state.pending_prompt = prompt_text
                st.rerun()

# --- Conversation History ---
for message in st.session_state.messages:
    avatar = "🧑‍💼" if message["role"] == "user" else "🤖"
    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])

# --- Chat Input (supports both typed input & clicked starter buttons) ---
typed_question = st.chat_input("Ask a question about HR policy...")
question = typed_question or st.session_state.pending_prompt

if question:
    # Clear pending starter prompt so it doesn't re-run on the next refresh
    st.session_state.pending_prompt = None

    logger.info("==== Streamlit Run: New Question Recieved ====")
    st.session_state.messages.append({"role": "user", "content": question})

    with st.chat_message("user", avatar="🧑‍💼"):
        st.markdown(question)

    with st.chat_message("assistant", avatar="🤖"):
        try:
            with st.spinner("Searching HR policy..."):
                answer = ask(agent, question)
            st.markdown(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})
        except Exception as e:
            logger.error(f"Error while answering question: {e}")
            error_msg = "Sorry, I ran into an issue while processing that question. Please try again."
            st.error(error_msg)
            st.session_state.messages.append({"role": "assistant", "content": error_msg})