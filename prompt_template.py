import dotenv
from langchain_groq import ChatGroq
from pydantic import BaseModel, Field

dotenv.load_dotenv()


class User(BaseModel):
    name: str = Field(description='The person’s name')
    age: int | None = Field(description='Age in years, if stated')
    companies: list[str] = Field(
        description='Companies associated with the person, if stated'
    )
    networth: str | None = Field(description='Net worth, if stated')


class Agent:
    def __init__(self):
        self.llm = ChatGroq(
            model='openai/gpt-oss-20b',
            temperature=0.1,
        )
        self.structure_llm = self.llm.with_structured_output(
            User, method='json_schema'
        )

    def extract_user(self, text: str) -> User:
        return self.structure_llm.invoke(text)

    def chat(self):
        text = (
            'Ada Lovelace (1815–1852) was an English mathematician. '
            'She is known for her work on Charles Babbage’s Analytical Engine. '
            'No companies or net worth are specified.'
        )
        print(self.extract_user(text))


def main():
    Agent().chat()


if __name__ == '__main__':
    main()
