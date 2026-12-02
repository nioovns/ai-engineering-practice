import dotenv
import os
from openai import OpenAI
import tiktoken
dotenv.load_dotenv()

class ChatBot:
    def __init__(self):
        self.llm = OpenAI(
            api_key = os.getenv("GROQ_API_KEY"),
            base_url = "https://api.groq.com/openai/v1"
            
        )

        self.messages = [
            {'role': 'system', 'content':''' 
                you are a helpful assistant. 
                your name is nikooBot. 
                introduce yourself in the first response. 
                give short answers
                '''}
        ]

        self.total_tokens = 0

    def bot(self, message):
        self.messages.append({'role': 'user', 'content': message })
        
        response = self.llm.chat.completions.create(
            model = "openai/gpt-oss-120b",
            messages = self.messages,
            temperature = 0.7,
            max_tokens = 100,
            stream = True
        )
        
        response_text = ''
        for chunk in response:
            
            if chunk.choices:
                delta = chunk.choices[0].delta.content
                if delta:
                    print(delta, end='', flush= True)
                    response_text += delta
                    
            if chunk.usage:
                self.total_tokens = self.total_tokens + chunk.usage.total_tokens
        
        print()
        self.messages.append({'role': 'assistant', 'content': response_text })
        self.trim_messages()

    def chat(self):
        encoding = tiktoken.get_encoding('cl100k_base')
        while True:
            user_input = input("ask anything (enter \"q\" to leave): ").strip().lower()
            
            if user_input == "q":
                print("see you later! ")
                break
            token_count = len(encoding.encode(user_input))
            
            if token_count > 10:
                print("try shorter prompt!")
                continue
            
            self.bot(user_input)

    def report(self):
        for message in self.messages:
            print(message) 
            
        print(self.total_tokens)      
    
    def trim_messages(self, max_number = 4):
        if len(self.messages) < max_number:
            return
        
        system_messages = [m for m in self.messages if m['role'] == 'system']
        other_messages = [m for m in self.messages if m['role'] != 'system']
        
        trimed_messages = other_messages[-max_number:]
        self.messages = [*system_messages, *trimed_messages]
        
        
        
           
def main():
    bot = ChatBot()
    bot.chat()
    bot.report()


if __name__ == '__main__':
    main()
    