from fastapi import FastAPI, HTTPException, Form
from llm_ollama import call_llm
from agent import ChatAgent

app = FastAPI()

chat_agent = ChatAgent()

# this api we are exposing using /chat key and hitting from postman using http://127.0.0.1:9001/chat. This  http://127.0.0.1:9001 is given by FastApi
@app.post("/chat")
async def chat(query: str = Form(...)):
    if not query.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty")

    result = await chat_agent.run(query)

    return {
        "answer": result
    }

    
    # if not usig mcp tool then directly call llm to get result
   # return {
   #     "answer": call_llm(query) # passing our query to ollama class function to get response from ollama
   # }

