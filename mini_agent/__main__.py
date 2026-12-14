import readline
from .agent import MiniAgent
from .llm import LLMClient

if __name__ == "__main__":
    miniagent = MiniAgent()

    while True:
        try:
            question = input("你：")
            if question.lower() == "exit":
                break
            elif not question.strip():
                continue
            else:
                print(miniagent.run(question))
        except (KeyboardInterrupt, EOFError):
            break
