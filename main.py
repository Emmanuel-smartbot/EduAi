from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import os, requests

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def home():
    with open("index.html", encoding="utf-8") as f:
        return f.read()

@app.post("/ask")
def ask(data: dict):
    question = data.get("question", "")
    mode = data.get("mode", "Ask AI")
    key = os.getenv("GEMINI_API_KEY")

    if not key:
        return {"answer": "Add GEMINI_API_KEY in Render Environment Variables first."}

    prompt = f"You are EduAI, a Nigerian tutor for WAEC and JAMB students. Mode: {mode}. Explain simply with examples. Question: {question}"

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={key}"
    r = requests.post(url, json={"contents": [{"parts": [{"text": prompt}]}]})
    result = r.json()

    try:
        answer = result["candidates"][0]["content"]["parts"][0]["text"]
    except:
        answer = "AI error. Check your Gemini API key in Render."

    return {"answer": answer}