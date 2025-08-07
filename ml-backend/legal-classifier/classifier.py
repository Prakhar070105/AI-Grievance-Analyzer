import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("OPENROUTER_API_KEY")
MODEL = "mistralai/mistral-7b-instruct"

def build_prompt(text):
    return f"""
You are a legal AI assistant trained to process police complaints in India.

TASK: Analyze the complaint below and return:
- ipc_sections: List of Indian Penal Code sections (in quotes)
- case_nature: "Civil" or "Criminal"
- crime_degree: "Minor", "Moderate", or "Severe"
- summary: One-sentence legal summary of the issue

Example JSON output:
{{
  "ipc_sections": ["498A", "323"],
  "case_nature": "Criminal",
  "crime_degree": "Severe",
  "summary": "This involves domestic violence and physical assault, which requires legal action under 498A and 323 IPC."
}}

Complaint:
\"\"\"{text}\"\"\"
"""

def call_model(prompt):
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    body = {
        "model": MODEL,
        "messages": [
            { "role": "user", "content": prompt }
        ]
    }

    try:
        response = requests.post("https://openrouter.ai/api/v1/chat/completions", headers=headers, json=body)
        content = response.json()['choices'][0]['message']['content']
        return eval(content)  # Returns dictionary
    except Exception as e:
        print("⚠️ Error:", e)
        return {"error": "AI failed", "raw": content}

def classify_complaint(text):
    prompt = build_prompt(text)
    return call_model(prompt)
