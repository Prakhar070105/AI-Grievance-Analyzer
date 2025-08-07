import requests
import os
import json
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("OPENROUTER_API_KEY")
MODEL = "mistralai/mistral-7b-instruct"

def build_prompt(text):
    return f"""
You are an AI trained to analyze police complaints.

Extract the following:
- Victim's full name
- Accused person's full name
- A list of claims with short titles
- Assign each claim to one of these 5 categories:
  ["Theft", "Harassment", "Property Dispute", "Civic Issue", "Domestic Violence"]

Return a JSON like:
{{
  "victim": "name",
  "accused": "name",
  "claims": [
    {{
      "claim": "short text",
      "category": "category name"
    }}
  ]
}}

Text: {text}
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

    response = requests.post("https://openrouter.ai/api/v1/chat/completions", headers=headers, json=body)

    if response.status_code != 200:
        print("Model error:", response.text)
        return {"error": "AI model failed", "details": response.text}

    try:
        content = response.json()['choices'][0]['message']['content']
        return json.loads(content.strip())
    except Exception as e:
        print("Parsing error:", e)
        return {"error": "Failed to parse AI output", "raw": content}

def extract_claims(text):
    prompt = build_prompt(text)
    return call_model(prompt)

