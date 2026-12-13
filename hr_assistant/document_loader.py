""" Step1: Read  the raw documents from the data folder"""

from langchain_community.document_loaders import TextLoader
from hr_assistant import config

def load_document(file_path : str = config.DATA_FILE_PATH):
    """ load .txt file and return it as a langchain document """
    loader = TextLoader(file_path, 'utf-8')
    return loader.load()


