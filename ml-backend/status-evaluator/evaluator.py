import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("OPENAI_API_KEY")

def evaluate_petition(claims, ipc_sections, flaws, rating):
    prompt = f"""
You are a senior police officer AI supervisor. Based on the following petition summary, decide the overall petition status.

- Extracted Claims: {claims}
- IPC Sections Suggested: {ipc_sections}
- IO Report Flaws: {flaws}
- IO Report Rating: {rating}/5

Decide the petition status as one of the following: "Closed", "Reinvestigate", or "Escalate". Explain your reasoning.

Return your result in this JSON format:
{{
  "suggested_status": "...",
  "reason": "..."
}}
"""

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "gpt-3.5-turbo",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.3
    }

    response = requests.post("https://openrouter.ai/api/v1/chat/completions", json=payload, headers=headers)

    try:
        return response.json()["choices"][0]["message"]["content"]
    except Exception as e:
        return {"error": "Petition evaluation failed", "details": str(e)}
