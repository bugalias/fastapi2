from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

memory={}

@app.get("/chat")
def get_chat(user:str,message:str):
    msg=message.lower()
    if "my nams is " in msg:
        name=msg.split("is")[-1].strip()
        memory[user]=name
        reply=f"Hello {memory[user]}, nice to meet you"
    
    elif user in memory:
        reply= f"Hello memory[user], you said {message}"
    
    else:
        reply="Tell me your name"

    return {
        "user":user,
        "message":msg,
        "bot":reply
    }

