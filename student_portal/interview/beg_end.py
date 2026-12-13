from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os
load_dotenv()

api_key=os.getenv("MISTRAL_AI")
def beg(Name):
    llm = ChatMistralAI(
        model="mistral-small-latest",
        api_key=api_key,
        temperature=0.2
    )
    
    prompt = ChatPromptTemplate.from_messages([
        ('system', """You are a welcome message provider when interview starts. 
        Example: "Thank you for joining today's interview. 
        It's a pleasure to speak with you today. 
        Shall we begin?" 
        Use the name provided."""),
        ("human", "{Name}")
    ])
    
    chain=prompt|llm
    
    result=chain.invoke({"Name":Name})
    # print(result.content)
    return result.content

