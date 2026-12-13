"""  step 2: Split he data into smaller chunks"""

from langchain_text_splitters import RecursiveCharacterTextSplitter
from hr_assistant import config
from hr_assistant.document_loader import load_document

def split_documents(documents):
    """ Splits the documents into small chunks"""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size = config.CHUNK_SIZE,
        chunk_overlap = config.CHUNK_OVERLAP
    )
    chunks = splitter.split_documents(documents)
    return chunks