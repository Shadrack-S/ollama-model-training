from fastapi import FastAPI,Query
from ollama import chat,_types
from ollama import ChatResponse

app = FastAPI()

@app.get("/")
def home():
    
    return {"Hello": "World"}


@app.get("/ask")
def ask(prompt: str = Query(...)):
    # Define the message history with system persona
    payload = [
        {'role': 'system', 'content': 'Your name is EVA. You are a helpful assistant.'},
        {'role': 'user', 'content': prompt}
    ]
    try:
        response = chat(
            model='gemma:2b',
            messages=payload
        )
        message = getattr(response, 'message', None)
        # Response content might be in response.content or similar
        reply = message.content if message and hasattr(message, 'content') else str(response)
        return {"reply": reply}
    except _types.ResponseError as e:
        return {"error": str(e)}