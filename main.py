from hr_assistant.pipeline import ask, build_hr_assistant





def main():
    agent = build_hr_assistant()
    question = "What is the leave policy of your organization?"
    response = ask(agent, question)
    
    print('='*30)
    print(f"Question: {question}")
    print("-"*30)
    print(f"Agent Response: {response}")

if __name__ == '__main__':
    main()