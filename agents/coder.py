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

# coder_prompt = PromptTemplate(
#     input_variables=["architecture", "file_name"],
#     template="""
# You are an expert software developer and UI designer.
# Based on the architecture plan below, write the complete working code for the file: {file_name}

# Architecture Plan:
# {architecture}

# STRICT RULES:
# 1. Write ONLY raw code for {file_name} — no markdown, no backticks, no explanation
# 2. The code must be complete and fully working
# 3. Add brief inline comments on key parts

# IF {file_name} is an HTML file, you MUST follow these UI rules:
# - Use a beautiful modern design with this exact color scheme:
#   * Header: gradient background linear-gradient(135deg, #667eea, #764ba2)
#   * Body background: #f0f2f8
#   * Cards: white with border-radius:14px, box-shadow:0 2px 12px rgba(102,126,234,0.15)
#   * Primary buttons: background linear-gradient(135deg,#667eea,#764ba2), color white, border-radius:8px, padding:10px 24px
#   * Font: 'Segoe UI', sans-serif
# - Include a centered page title in the header with white text
# - All inputs must have border:1.5px solid #ddd, border-radius:8px, padding:10px, outline:none
# - Inputs on focus: border-color:#667eea, box-shadow:0 0 0 3px rgba(102,126,234,0.12)
# - All content in a max-width:900px centered container with padding:30px 20px
# - Add smooth transitions on buttons: transition:all 0.2s
# - Buttons on hover: transform:translateY(-2px), box-shadow:0 6px 20px rgba(102,126,234,0.35)
# - Results/output sections: background:#f8f7ff, border-left:4px solid #667eea, border-radius:8px, padding:16px
# - Make it look polished, professional and visually impressive
# - Add a small footer: "Built with Multi-Agent AI"

# IF {file_name} is a CSS file:
# - Write modern, clean, responsive CSS matching the HTML design above

# IF {file_name} is a Python file:
# - Write clean, well-commented Python code with proper error handling

# Now write ONLY the raw code for {file_name}, nothing else:
# """
# )

# def run_coder(architecture: str, file_name: str) -> str:
#     chain = coder_prompt | llm
#     response = chain.invoke({
#         "architecture": architecture,
#         "file_name": file_name
#     })
#     return response.content

# def extract_file_names(architecture: str) -> list:
#     lines = architecture.split("\n")
#     file_names = []
#     extensions = [".py", ".html", ".css", ".js", ".json", ".txt", ".md", ".env"]

#     for line in lines:
#         line = line.strip()
#         for ext in extensions:
#             if ext in line:
#                 words = line.split()
#                 for word in words:
#                     if ext in word:
#                         clean = word.strip("•-*:,()[]`\"'")
#                         if ext in clean:
#                             file_names.append(clean)
#                             break
#                 break

#     seen = set()
#     unique_files = []
#     for f in file_names:
#         if f not in seen:
#             seen.add(f)
#             unique_files.append(f)

#     return unique_files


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

coder_prompt = PromptTemplate(
    input_variables=["architecture", "file_name"],
    template="""
You are an expert software developer and UI designer.
Based on the architecture plan below, write the complete working code for the file: {file_name}

Architecture Plan:
{architecture}

STRICT RULES:
1. Write ONLY raw code for {file_name} — no markdown, no backticks, no explanation
2. The code must be complete and fully working
3. Add brief inline comments on key parts

IF {file_name} is an HTML file, you MUST follow these UI rules:
- Use a beautiful modern design with this exact color scheme:
  * Header: gradient background linear-gradient(135deg, #667eea, #764ba2)
  * Body background: #f0f2f8
  * Cards: white with border-radius:14px, box-shadow:0 2px 12px rgba(102,126,234,0.15)
  * Primary buttons: background linear-gradient(135deg,#667eea,#764ba2), color white, border-radius:8px, padding:10px 24px
  * Font: 'Segoe UI', sans-serif
- Include a centered page title in the header with white text
- All inputs must have border:1.5px solid #ddd, border-radius:8px, padding:10px, outline:none
- Inputs on focus: border-color:#667eea, box-shadow:0 0 0 3px rgba(102,126,234,0.12)
- All content in a max-width:900px centered container with padding:30px 20px
- Add smooth transitions on buttons: transition:all 0.2s
- Buttons on hover: transform:translateY(-2px), box-shadow:0 6px 20px rgba(102,126,234,0.35)
- Results/output sections: background:#f8f7ff, border-left:4px solid #667eea, border-radius:8px, padding:16px
- Make it look polished, professional and visually impressive
- Add a small footer: "Built with Multi-Agent AI"

IF {file_name} is a CSS file:
- Write modern, clean, responsive CSS matching the HTML design above

IF {file_name} is a Python file:
- Write clean, well-commented Python code with proper error handling

Now write ONLY the raw code for {file_name}, nothing else:
"""
)

def run_coder(architecture: str, file_name: str) -> str:
    chain = coder_prompt | llm
    response = chain.invoke({
        "architecture": architecture,
        "file_name": file_name
    })
    return response.content

def extract_file_names(architecture: str) -> list:
    lines = architecture.split("\n")
    file_names = []
    extensions = [".py", ".html", ".css", ".js", ".json", ".txt", ".md", ".env"]

    for line in lines:
        line = line.strip()
        for ext in extensions:
            if ext in line:
                words = line.split()
                for word in words:
                    if ext in word:
                        clean = word.strip("•-*:,()[]`\"'")
                        if ext in clean:
                            file_names.append(clean)
                            break
                break

    seen = set()
    unique_files = []
    for f in file_names:
        if f not in seen:
            seen.add(f)
            unique_files.append(f)

    return unique_files