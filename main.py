from fastapi import FastAPI, Depends, HTTPException, Header
import ollama
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
print("API_KEY desde env:", repr(API_KEY))

API_KEY_CREDITS = {API_KEY: 5}
print("API_KEY_CREDITS:", API_KEY_CREDITS)

app = FastAPI()

def verify_api_key(api_key: str = Header(..., alias="x-api-key")):
    api_key = api_key.strip()

    if api_key not in API_KEY_CREDITS:
        raise HTTPException(status_code=401, detail="API key inválida")

    if API_KEY_CREDITS[api_key] <= 0:
        raise HTTPException(status_code=403, detail="Sin créditos")

    return api_key




@app.post("/generate")
def generate(prompt: str, api_key: str = Depends(verify_api_key)):
    API_KEY_CREDITS[api_key] -= 1
    response = ollama.chat(
        model="mistral",
        messages=[{"role": "user", "content": prompt}]
    )
    return {"response": response["message"]["content"]}

