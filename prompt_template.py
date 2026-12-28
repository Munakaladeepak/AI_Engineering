import os
import dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.prompts import PromptTemplate

dotenv.load_dotenv()


class Agent:
    def __init__(self):
        self.llm = ChatGroq(
            model="openai/gpt-oss-20b",
            temperature=0.5,
        )

    def chat(self):
        template = '''Dear {user_name}
        Apologiizing for the bad experience ,we will set an appointment to further dicuss your problem 

        Sincerely 
        {brand_name}
        '''
        prompt = PromptTemplate(
            input_variables=['user_name', 'brand_name'], template=template)
        result = prompt.format(user_name='Alex', brand_name="Neo_learn")

        print(result)


def main():
    agent = Agent()
    agent.chat()


if __name__ == '__main__':
    main()
