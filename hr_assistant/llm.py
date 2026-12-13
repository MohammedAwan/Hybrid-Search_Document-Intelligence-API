"""Step 6: Connect to the LLM """

from langchain_groq import ChatGroq
from hr_assistant import config

def get_llm():
    llm = ChatGroq(model= config.LLM_MODEL_NAME, api_key= config.GROQ_API_KEY, temperature = 0)
    return llm