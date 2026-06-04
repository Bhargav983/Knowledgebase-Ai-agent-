from langchain_google_genai import ChatGoogleGenerativeAI

from .pdf_reader import get_company_text
import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load the variables from .env into the system environment
load_dotenv()

def ask_company_agent(question):

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=os.getenv("GEMINI_API_KEY"),
        temperature=0.3
    )

    company_text = get_company_text()

    prompt = f"""
    You are a Company Knowledge Agent.

    Answer only using the information below.

    {company_text}

    Question:
    {question}
    """

    response = llm.invoke(prompt)

    return response.content