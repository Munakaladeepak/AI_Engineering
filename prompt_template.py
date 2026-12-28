import os
import dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from pydantic import BaseModel, Field
dotenv.load_dotenv()


class User(BaseModel):
    name: str = Field(description='The name of the user')
    age: int = Field(description="The age of the User")
    companies: list[str] = Field(
        description="The companies associated of the user")
    networth: str = Field(description='The networth of the user')


class Agent:
    def __init__(self):
        self.llm = ChatGroq(
            model="openai/gpt-oss-20b",
            temperature=0.5,
        )

    def chat(self):
        history = [
            HumanMessage('I am tired'),
            AIMessage('>>> Ich Bin mide <<<'),
            HumanMessage('I hate you'),
            AIMessage('>>> Ich hasse dich <<<'),

        ]

        prompt = ChatPromptTemplate.from_messages([
            ('system', 'you are a translator from the {origin} to {to}'),
            ('use the conversation history to properlyanswer the answer in structed format as the previous conversation'),
            MessagesPlaceholder(variable_name='conversation_history'),
            ('human', '{input}')
        ])

        chain = prompt | self.llm
        response = chain.invoke(
            {'origin': 'English',
             'to': 'German',
             'conversation_history': history,
             'input': "I love you"}
        )
        print(response.content)


def main():
    agent = Agent()
    agent.chat()


if __name__ == '__main__':
    main()
