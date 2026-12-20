"""step 5: wraps the python functions with langchain tool decorator"""
from hr_assistant.vector_store import get_retriever
from langchain.tools import tool
from hr_assistant.logger import get_logger

logger = get_logger(__name__)

def create_search_tool(retriever):
    """Returns a @tool function that searches the HR policy document"""
    @tool
    def search_hr_policy(question:str) -> str:
        """Search the hr policy document for information related to leaves, Notice period etc"""
        logger.info("search_hr_policy invoked with the query: %s", question)
        matching_chunks = retriever.invoke(question)
        logger.info("search_hr_policy retrieved %d matching chunks", len(matching_chunks))
        return "\n\n".join(chunk.page_content for chunk in matching_chunks)
    
    return search_hr_policy