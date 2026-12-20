""" Step1: Read  the raw documents from the data folder"""

from langchain_community.document_loaders import TextLoader
from hr_assistant import config
from hr_assistant.logger import get_logger

logger = get_logger(__name__)

def load_document(file_path : str = config.DATA_FILE_PATH):
    """ load .txt file and return it as a langchain document """
    
    logger.info("Loading Documents from ", file_path)
    loader = TextLoader(file_path, 'utf-8')
    documents = loader.load()
    logger.info("Loaded %d Documents ", len(documents))
    
    return documents


