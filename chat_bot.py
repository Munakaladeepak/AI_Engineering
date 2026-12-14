import dotenv
import os
from openai import OpenAI
import tiktoken
from transformers import AutoTokenizer

dotenv.load_dotenv()

# llm = OpenAI(
#     api_key=os.getenv('GROQ_API_KEY'),
#     base_url='https://api.groq.com/openai/v1'
# )
# messages = [
#     {
#         'role': 'user',
#         'content': '''your are a helpful assistan,your name is MJ Introduce yourself in the first message . give Short and helpfull answer'''
#     }
# ]
# total_tokens = 0

# System prompt


class ChatBot:
    def __init__(self):
        # self.HF_TOKEN = os.getenv('HF_TOKEN')

        self.llm = OpenAI(
            api_key=os.getenv('GROQ_API_KEY'),
            base_url='https://api.groq.com/openai/v1'
        )

        self.messages = [
            {
                'role': 'user',
                'content': '''your are a helpful assistan,your name is MJ Introduce yourself in the first message . give Short and helpfull answer'''
            }
        ]
        self.total_tokens = 0
        self.input_tokens = 0
        self.output_tokens = 0
        self.iteration = 0

    def trim_message(self, max_number=4):
        if len(self.messages) < max_number:
            return
        system_messages = [m for m in self.messages if m['role'] == 'system']
        other_messages = [m for m in self.messages if m['role'] != 'system']

        trimmed_messags = other_messages[-max_number:]
        self.messages = [*system_messages, *trimmed_messags]

    def summarize_messages(self):
        if self.iteration % 5 != 0:
            return
        system_messages = [m for m in self.messages if m['role'] == 'system']
        other_messages = [m for m in self.messages if m['role'] != 'system']
        early_message, last_message = (other_messages[0:5], other_messages[5:])

        response = self.llm.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[{
                'role': 'system',
                'content': 'Summarize these messages concisely, keeping key facts and decision.'
            }, *early_message])

        summarized_message = {
            'role': 'system',
            'content': f'''This is the summary of the five early messages:
            {response.choices[0].message.content}
                '''
        }

        self.messages = [*system_messages, summarized_message, *last_message]
        print('summarization was sucess')

    def bot(self, message):
        self.messages.append({
            'role': 'user',
            'content': message
        })
        response = self.llm.chat.completions.create(model="openai/gpt-oss-20b",
                                                    messages=self.messages, stream=True)
        # response_text = response.choices[0].message.content

        response_text = ''
        for chunk in response:
            if chunk.choices:
                delta = chunk.choices[0].delta.content
                if delta:
                    print(delta, end="", flush="True")
                    response_text += delta

            if chunk.usage:
                self.total_tokens += chunk.usage.total_tokens
                self.input_tokens += chunk.usage.prompt_tokens
                self.output_tokens += chunk.usage.completion_tokens

        print()
        self.messages.append({
            'role': 'assistant',
            'content': response_text
        })

        self.trim_message()
        self.summarize_messages()
        return response_text

    def chat(self):
        encoding = AutoTokenizer.from_pretrained(
            'meta-llama/Llama-3.1-8B')

        while True:
            self.iteration += 1
            userinput = input(
                "Enter the user query {Enter q to exit}: ").strip().lower()
            if userinput == 'q':
                print('Good luck ')
                print(self.messages)
                break
            # token_count = len(encoding.encode(userinput))
            # print(token_count)
            self.bot(userinput)
            # print(botanswer)

    def report(self):
        for message in self.messages:
            print(message)
        print(f"Consumed Tokens : {self.total_tokens}")
        print(f'$ {(self.input_tokens*0.05+self.output_tokens*0.08)/1_000_000}')


def main():
    bot = ChatBot()
    bot.chat()
    # bot.report()


if __name__ == "__main__":
    main()
