"""Step 8: Wire and connect all the components in one ready to use agent 
   This is a single entry point that main.py  and app.py can access.
   Each step is handled by its own module
"""

from hr_assistant import config
from hr_assistant.agent import create_hr_agent
from hr_assistant.document_loader import load_document
from hr_assistant.llm import get_llm
from hr_assistant.splitter import split_documents
from hr_assistant.tools import create_search_tool
from hr_assistant.vector_store import (
    build_vector_store,
    get_retriever,
    load_vector_store,
    save_vector_store,
    vector_store_exists,
)
from hr_assistant.logger import get_logger
from hr_assistant.guardrails import input_safety, output_safety

logger = get_logger(__name__)

def build_vector_store_for_document(file_path: str = config.DATA_FILE_PATH):
    """Load + split + embed the document, reusing a saved index if we have one."""
    if vector_store_exists():
        print("Found a saved vector store on disk, loading it (fast, no re-embedding).")
        logger.info("Vector store already exists on disk, reusing it")
        return load_vector_store()

    print("No saved vector store found, building one from scratch...")
    logger.info("No vector store on disk, building one from scratch")
    documents = load_document(file_path)
    chunks = split_documents(documents)
    print(f"Loaded '{file_path}' and split it into {len(chunks)} chunks.")

    vector_store = build_vector_store(chunks)
    save_vector_store(vector_store)
    print("Vector store built and saved to disk for next time.")
    return vector_store

def build_hr_assistant(file_path: str = config.DATA_FILE_PATH):
    """Build the full RAG agent, ready to answer questions."""
    logger.info("Building HR assistant...")
    config.check_api_keys()

    vector_store = build_vector_store_for_document(file_path)
    retriever = get_retriever(vector_store)
    search_tool = create_search_tool(retriever)

    llm = get_llm()
    agent = create_hr_agent(llm, [search_tool])
    logger.info("HR assistant is ready to take questions")

    return agent

def ask(agent, question: str) -> str:
    """Ask the agent a question and 
    return its final answer as plain text."""
    logger.info("User question: %s", question)
    
    # Input Guard
    is_input_safe, reason = input_safety(question)
    
    if not is_input_safe:
        return "I can not help you with this question. Feel free to ask anything about company's HR policy documents"
    
    response = agent.invoke({"messages": [{"role": "user", "content": question}]})
    answer = response["messages"][-1].content
    
    # Output Guard
    
    is_output_safe, reason = output_safety(answer)
    
    if not is_output_safe:
            return "I can not help you with this question. Feel free to ask anything about company's HR policy documents"
        
    logger.info("Final answer: %s", answer)
    return answer