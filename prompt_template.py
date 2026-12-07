import os
import dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

dotenv.load_dotenv()

class Agent:
    def __init__(self):
        self.llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0.1)

    def chat(self):
        history = [
            HumanMessage('i am tired'),
            AIMessage('>>> خسته ام <<<'),
            HumanMessage('i love you'),
            AIMessage('>>> عاشقتم <<<'),
        ]
        prompt = ChatPromptTemplate.from_messages([
            ('system', """
            You are a translator from {origin} to {to}.

            Rules:
            1. Translate the user's input into {to}.
            2. Always wrap your translation with >>> and <<<.
            3. Do not provide explanations or additional text.
            4. Follow the exact output format:

            >>> translated text <<<
            """),
            MessagesPlaceholder(variable_name = 'history_variable'),
            ('human', '{input}')
        ])
        
        
        chain = prompt | self.llm
        response = chain.invoke({
            'history_variable': history,
            'origin': 'english',
            'to': 'persian',
            'input': 'i am happy'
        })
        print(response.content)






        

        
        


        
        
        


def main():

    agent = Agent()
    agent.chat()


if __name__ == '__main__':
    main()
