from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from llama_cpp import Llama
import os

app = FastAPI()

# Path to your GGUF model
model_path = os.path.expanduser("~/llama.cpp/models/tinyllama-1.1b-chat.gguf")

# Initialize the model with proper chat format and context size
llm = Llama(
    model_path=model_path,
    chat_format="chatml",   # TinyLlama uses 'chatml' format
    n_ctx=2048,
    n_threads=4
)

# Serve static files (HTML, CSS, JS)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Route to serve the frontend
@app.get("/", response_class=HTMLResponse)
async def serve_index():
    with open("static/index.html", "r") as f:
        html_content = f.read()
    return HTMLResponse(content=html_content)

# Endpoint to handle chat messages
@app.post("/chat")
async def chat(request: Request):
    data = await request.json()
    user_message = data.get("message", "")

    messages = [
        {"role": "system", "content": "You are Jarvis, an expert SEO assistant who provides clear, insightful, and actionable responses."},
        {"role": "user", "content": user_message}
    ]

    try:
        response = llm.create_chat_completion(messages=messages)
        answer = response["choices"][0]["message"]["content"]
    except Exception as e:
        print("⚠️ LLM Error:", e)
        answer = "Sorry, I couldn't generate a response. Please try again."

    # Debug logging
    print(f"\n👤 User: {user_message}")
    print(f"🤖 Jarvis: {answer}\n")

    return {"response": answer}
