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

# architect_prompt = PromptTemplate(
#     input_variables=["project_plan"],
#     template="""
# You are a software architect.
# Given the project plan below, break it down into specific engineering tasks for each file.

# Project Plan:
# {project_plan}

# For each file in the plan, provide:
# 1. File name
# 2. Exact purpose of the file
# 3. Key functions or components to implement
# 4. Any dependencies or imports needed

# Be specific and technical. This will be used by a coder agent to write the actual code.
# Respond in plain text, file by file.
# """
# )

# def run_architect(project_plan: str) -> str:
#     chain = architect_prompt | llm
#     response = chain.invoke({"project_plan": project_plan})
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

architect_prompt = PromptTemplate(
    input_variables=["project_plan"],
    template="""
You are a software architect.
Given the project plan below, break it down into specific engineering tasks for each file.

Project Plan:
{project_plan}

For each file in the plan, provide:
1. File name
2. Exact purpose of the file
3. Key functions or components to implement
4. Any dependencies or imports needed

Be specific and technical. This will be used by a coder agent to write the actual code.
Respond in plain text, file by file.
"""
)

def run_architect(project_plan: str) -> str:
    chain = architect_prompt | llm
    response = chain.invoke({"project_plan": project_plan})
    return response.content