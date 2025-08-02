import os

from decouple import config

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq

os.environ['GROQ_API_KEY'] = config('GROQ_API_KEY')

class AIBot:
    def __init__(self):
        self.__chat = ChatGroq(model='llama3-70b-8192')

    def invoke(self, question):
        prompt = PromptTemplate(
            input_variables=['texto'],
            template='''
             Você é um especialista em animais, diga curiosidade dos animais que o usário perguntar. Cominique de forma resumida e direta. use emoji quando possível.
            <texto>
            {texto}
            </texto>
            '''
        )
        chain = prompt | self.__chat | StrOutputParser()
        response = chain.invoke({
            'texto': question,
        })
        return response

