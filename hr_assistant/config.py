# All the configurations of application live here

import os
from dotenv import load_dotenv

load_dotenv()

#Environment variables
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
JINA_API_KEY = os.getenv("JINA_API_KEY")

LANGSMITH_TRACING = os.getenv("LANGSMITH_TRACING")
LANGSMITH_ENDPOINT=os.getenv("LANGSMITH_ENDPOINT")
LANGSMITH_API_KEY=os.getenv("LANGSMITH_API_KEY")
LANGSMITH_AGENT_ID=os.getenv("LANGSMITH_AGENT_ID")
LANGSMITH_AGENT_ENVIRONMENT=os.getenv("LANGSMITH_AGENT_ENVIRONMENT")

# File path
DATA_FILE_PATH = os.path.join('data','UAE_hr_policy.txt') # data\hr_policy.txt for testing
VECTOR_STORE_PATH = os.path.join('data','faiss_index')

# LLMs
LLM_MODEL_NAME = 'openai/gpt-oss-20b'
EMBEDDING_MODEL_NAME = 'jina-embeddings-v2-base-en'
GUARD_MODEL_NAME = 'openai/gpt-oss-safeguard-20b'

# CHUNK/SPLITTING CONFIG
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

#RETRIEVAL 
TOP_K_RESULTS = 3

# SYSTEM PROMPT
SYSTEM_PROMPT = (
    """You are an HR Assistant.
        You will Answer all user questions related to HR based on the ask_hr_agent() only.
        If you do not know the exact answer, you will clearly state 'I Dont Know'.
        You will not invent any information.
        You can reply normally for other questions.
        use good formating where ever required. display long calculations cleanly(in a tabular format if suitable)
        Formatting rule for math and formulas:
        - NEVER use LaTeX, MathJax, or backslash commands (such as \dfrac, \frac, \text, \times, $, or $$).
        - Write all formulas in clean, plain text using standard arithmetic symbols (+, -, *, /, =, parentheses).
        - Example: Write "(Monthly Basic Salary / 30) * 21" instead of "\dfrac{\text{Monthly Basic Salary}}{30} \times 21".
    """
)

def check_api_keys()-> None:
    """Check if API keys are setup, if not then aleart early
    """
    if not GROQ_API_KEY:
        raise ValueError("Missing Groq API key. Please add it to continue")
    if not JINA_API_KEY:
        raise ValueError("Missing Jina API key. Please add it to continue")