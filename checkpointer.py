import dotenv
from langchain.agents import create_agent
from langchain_core.messages import HumanMessage
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import InMemorySaver

dotenv.load_dotenv()


class Agent:
    def __init__(self):
        self.llm = ChatGroq(
            model='openai/gpt-oss-20b',
            temperature=0.5,
        )
        self.agent = create_agent(
            model=self.llm,
            tools=[],
            system_prompt='Give short answers.',
            checkpointer=InMemorySaver(),
        )

    def chat_loop(self):
        sessions = ('session_1', 'session_2')
        active_session_index = 0

        while True:
            active_session = sessions[active_session_index]
            user_input = input(
                f'({active_session}) Ask something (q to quit, ch to switch sessions): '
            ).strip()
            command = user_input.casefold()

            if command == 'q':
                print('Goodbye.')
                break
            if command == 'ch':
                active_session_index = (active_session_index + 1) % len(sessions)
                print(f'Switched to {sessions[active_session_index]}.')
                continue
            if not user_input:
                continue

            config = {'configurable': {'thread_id': active_session}}
            response = self.agent.invoke(
                {'messages': [HumanMessage(content=user_input)]}, config=config
            )
            print(response['messages'][-1].content)


def main():
    Agent().chat_loop()


if __name__ == '__main__':
    main()
