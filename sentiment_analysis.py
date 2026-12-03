import dotenv
import os
from openai import OpenAI
from transformers import pipeline

dotenv.load_dotenv()

class Analysis:
    def __init__(self):
        self.classifier = pipeline("zero-shot-classification", model="typeform/distilbert-base-uncased-mnli")
        
    def sentiment_analysis(self, text):
        labels = ['positive', 'negative', 'neutral']
        result = self.classifier(text, candidate_labels= labels)
        return result

    def chat(self):
        while True:
            user_input = input("ask anything (enter \"q\" to leave): ").strip().lower()
            
            if user_input == "q":
                print("see you later! ")
                break
            
            sentiment = self.sentiment_analysis(user_input)
            print(sentiment['labels'])
            print(sentiment['scores'])

    
def main():
    ana = Analysis() 
    ana.chat()


if __name__ == '__main__':
    main()
    