import dotenv
import os
from openai import OpenAI

dotenv.load_dotenv()

llm = OpenAI(
    api_key = os.getenv("GROQ_API_KEY"),
    base_url = "https://api.groq.com/openai/v1"
    
)

def bot(message):
    response = llm.chat.completions.create(
        model = "openai/gpt-oss-120b",
        messages =[
            {'role': 'user', 'content': message }
        ],
        temperature = 0.7,
        max_tokens = 100
    )
    return response.choices[0].message.content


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


if __name__ == '__main__':
    main()
    