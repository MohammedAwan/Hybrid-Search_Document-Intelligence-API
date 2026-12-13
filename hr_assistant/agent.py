"""Step 7: Create an agent with llm and tools"""

from langchain.agents import create_agent
from hr_assistant import config

def create_hr_agent(llm,tools):
    """Creates a langchain agent when provided with llm and tools"""
    agent = create_agent(
        model = llm,
        tools = tools,
        system_prompt= config.SYSTEM_PROMPT
    )
    return agent