"""Step 3: Turn text into vectors"""

from langchain_community.embeddings import JinaEmbeddings
from hr_assistant import config
from hr_assistant.logger import get_logger

logger = get_logger(__name__)

def get_embeddings_model():
    """returns the embeddings model"""
    
    logger.info("Loading the embeddings model  %s", config.EMBEDDING_MODEL_NAME)
    return JinaEmbeddings(model_name=config.EMBEDDING_MODEL_NAME, jina_api_key= config.JINA_API_KEY) 