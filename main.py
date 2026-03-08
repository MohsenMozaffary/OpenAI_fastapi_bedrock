from fastapi import FastAPI
from pydantic import BaseModel
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langchain_core.messages import messages_from_dict
from typing import List, Dict, Any
import os

app = FastAPI()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY environment variable not set")
llm = ChatOpenAI(model = "gpt-4o", temperature = 0, api_key = api_key)

class prompt_api(BaseModel):
    prompt: List[Dict[str, Any]]


@tool
def retriever_tool(query:str) -> str:
    """
    Retrieve relevant documents from a PDF database.

    Args:
       query: the user query used to retrieve relevant information
    """

    output = ""

    return output

tools = [retriever_tool]

llm = llm.bind_tools(tools)

@app.post("/ask_openai")
async def ask_openai(data: prompt_api):
    messages = messages_from_dict(data.prompt)
    response = llm.invoke(messages)

    return {"result": response.model_dump()}


