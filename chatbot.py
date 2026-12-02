import dotenv
import os
from openai import OpenAI

dotenv.load_dotenv()

llm = OpenAI(
    api_key = os.getenv("GROQ_API_KEY"),
    base_url = "https://api.groq.com/openai/v1"
    
)

messages = [
    {'role': 'system', 'content':''' 
        you are a helpful assistant. 
        your name is nikooBot. 
        introduce yourself in the first response. 
        give short answers
        '''}
]

def bot(message):
    messages.append({'role': 'user', 'content': message })
    
    response = llm.chat.completions.create(
        model = "openai/gpt-oss-120b",
        messages = messages,
        temperature = 0.7,
        max_tokens = 100
    )
    response_text = response.choices[0].message.content
    messages.append({'role': 'assistant', 'content': response_text })
    return response_text


def chat():
    while True:
        user_input = input("ask anything (enter \"q\" to leave): ").strip().lower()
        
        if user_input == "q":
            print("see you later! ")
            break
        
        bot_answer = bot(user_input)
        print(bot_answer)
        
            
def main():
    chat()
    print(messages)


if __name__ == '__main__':
    main()
    