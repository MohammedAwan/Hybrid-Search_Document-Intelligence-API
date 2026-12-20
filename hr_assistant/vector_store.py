""" Step 4: Store embeddings into a vector store"""
import os
from langchain_community.vectorstores import FAISS
from hr_assistant import config
from hr_assistant.embeddings import get_embeddings_model
from hr_assistant.logger import get_logger

logger = get_logger(__name__)

def build_vector_store(documents):
    logger.info("Embedding %d chunk(s) and building FAISS index...", len(documents))
    embeddings_model = get_embeddings_model()
    vector_store = FAISS.from_documents(documents, embeddings_model)
    logger.info("FAISS index built in memory")
    return vector_store

def save_vector_store(vector_store, path:str = config.VECTOR_STORE_PATH) -> None:
    """Save the FAISS store to ROM"""
    vector_store.save_local(path)
    print(f"Vector store saved at {path}")
    logger.info("Saved FAISS index to '%s'", path)
    
def load_vector_store(path:str = config.VECTOR_STORE_PATH):
    logger.info("Loading FAISS index from '%s'", path)
    embeddings_model = get_embeddings_model()
    return FAISS.load_local(path,embeddings_model, allow_dangerous_deserialization=True)

def vector_store_exists(path:str = config.VECTOR_STORE_PATH)-> bool:
    """Checks if the vector store exists at the given path"""
    return os.path.exists(os.path.join(path, "index.faiss"))

def get_retriever(vector_store, top_k : int = config.TOP_K_RESULTS):
    """Returns the vector store as a retriever"""
    logger.info("Creating retriever with top_k=%d", top_k)
    return vector_store.as_retriever(search_kwargs={"k": top_k})