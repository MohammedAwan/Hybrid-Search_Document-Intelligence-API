"""Step 3: Turn text into vectors"""

from langchain_community.embeddings import JinaEmbeddings
from hr_assistant import config

def get_embeddings_model():
    """returns the embeddings model"""
    return JinaEmbeddings(model_name=config.EMBEDDING_MODEL_NAME, jina_api_key= config.JINA_API_KEY) 