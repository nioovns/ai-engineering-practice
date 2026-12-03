import dotenv
import os
from openai import OpenAI
dotenv.load_dotenv()

class Analysis:
    def __init__(self):
        self.llm = OpenAI(
            api_key = os.getenv("GROQ_API_KEY"),
            base_url = "https://api.groq.com/openai/v1"
            
        )

        self.messages = [
            {'role': 'system', 'content':''' 
                classify the sentiment of the text as positive, negative or neutral.
                '''},
            {'role': 'user', 'content':'I loved this movie'},
            {'role': 'assistant', 'content':'positive'},
            {'role': 'user', 'content':'it was terrible'},
            {'role': 'assistant', 'content':'negative'},
            {'role': 'user', 'content':'I have no idea'},
            {'role': 'assistant', 'content':'neutral'},
        ]
        
    def sentiment_analysis(self, text):
        response = self.llm.chat.completions.create(
            model = "openai/gpt-oss-120b",
            messages = [
                *self.messages,
                {'role': 'user', 'content': text}
                ],
            temperature = 0.1,
        )
        return response.choices[0].message.content
    
def main():
    ana = Analysis() 
    sent = ana.sentiment_analysis("hated this movie omg! ")
    print(sent)


if __name__ == '__main__':
    main()
    