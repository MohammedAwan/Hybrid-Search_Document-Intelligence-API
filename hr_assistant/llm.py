"""Step 6: Connect to the LLM """

from langchain_groq import ChatGroq
from hr_assistant import config
from hr_assistant.logger import get_logger

logger = get_logger(__name__)

def get_llm():
    logger.info("Loading the LLM '%s'", config.LLM_MODEL_NAME )
    llm = ChatGroq(model= config.LLM_MODEL_NAME, api_key= config.GROQ_API_KEY, temperature = 0)
    return llm