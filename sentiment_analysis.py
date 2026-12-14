import dotenv
from transformers import pipeline
from openai import OpenAI
import os

dotenv.load_dotenv()


class Analyzer:
    def __init__(self):

        self.classifier = pipeline(
            'zero-shot-classification', 'typeform/distilbert-base-uncased-mnli')

        self.messages = [{
            'role': 'system',
            'content': 'Classify the sentiment of the text as positive, negative or nuetral'
        }, {
            'role': 'user',
            'content': 'I absolutley loved the restaurent'
        }, {
            'role': 'assistant',
            'content': 'sentiment:positive'
        }, {
            'role': 'user',
            'content': 'The wait time was too long '
        }, {
            'role': 'assistant',
            'content': 'sentiment: Negative'
        }, {
            'role': 'user',
            'content': 'it was an average experience, nothing special'
        }, {
            'role': 'assistant',
            'content': 'sentiment: neutral'
        }
        ]

    def sentiment_analysis(self, text):
        labels = ['positive', 'negative', 'neutral']
        result = self.classifier(text, candidate_labels=labels)
        return result


def main():
    analyzer = Analyzer()
    print(analyzer.sentiment_analysis('The movie is good but not bad'))


if __name__ == "__main__":
    main()
