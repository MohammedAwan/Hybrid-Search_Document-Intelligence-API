from hr_assistant.pipeline import ask, build_hr_assistant
from hr_assistant.logger import get_logger

logger = get_logger(__name__)




def main():
    logger.info("===== CLI Run Started =====")
    agent = build_hr_assistant()
    question = "What is the leave policy of your organization?"
    response = ask(agent, question)
    
    print('='*30)
    print(f"Question: {question}")
    print("-"*30)
    print(f"Agent Response: {response}")
    logger.info("===== CLI Run Finished =====")

if __name__ == '__main__':
    main()