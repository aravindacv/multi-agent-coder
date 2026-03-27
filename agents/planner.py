# from langchain_groq import ChatGroq
# from langchain_core.prompts import PromptTemplate
# from dotenv import load_dotenv
# import os

# load_dotenv()

# llm = ChatGroq(
#     api_key=os.getenv("GROQ_API_KEY"),
#     model_name="llama-3.3-70b-versatile",
#     temperature=0.3
# )

# planner_prompt = PromptTemplate(
#     input_variables=["user_request"],
#     template="""
# You are a software project planner. 
# Given the user request below, create a clear project plan.

# User Request: {user_request}

# Your output should include:
# 1. Project name
# 2. Project description
# 3. List of files needed (e.g., index.html, app.py, style.css)
# 4. Brief purpose of each file

# Respond in plain text, be concise and clear.
# """
# )

# def run_planner(user_request: str) -> str:
#     chain = planner_prompt | llm
#     response = chain.invoke({"user_request": user_request})
#     return response.content


from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.1-8b-instant",
    temperature=0.3
)

planner_prompt = PromptTemplate(
    input_variables=["user_request"],
    template="""
You are a software project planner.
Given the user request below, create a clear project plan.

User Request: {user_request}

Your output should include:
1. Project name
2. Project description
3. List of files needed (e.g., index.html, app.py, style.css)
4. Brief purpose of each file

Respond in plain text, be concise and clear.
"""
)

def run_planner(user_request: str) -> str:
    chain = planner_prompt | llm
    response = chain.invoke({"user_request": user_request})
    return response.content