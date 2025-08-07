import os
import requests
import json
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("OPENAI_API_KEY")
MODEL = "gpt-3.5-turbo"

def generate_checklist(claims):
    if not claims or not isinstance(claims, list):
        return {"error": "No valid claims provided"}

    formatted_claims = "\n".join([
        f"- {c['claim']} (Category: {c['category']})" for c in claims
    ])

    prompt = f"""
You are an AI police assistant. Based on the following complaint claims, suggest a step-by-step investigation checklist for each category.

CLAIMS:
{formatted_claims}

Return the result strictly in this JSON format:
{{
  "checklists": [
    {{
      "category": "Category Name",
      "steps": ["Step 1", "Step 2"]
    }}
  ]
}}
"""

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.2
    }

    try:
        response = requests.post("https://openrouter.ai/api/v1/chat/completions", json=payload, headers=headers)
        response.raise_for_status()
        ai_reply = response.json()["choices"][0]["message"]["content"]

        return json.loads(ai_reply.strip())

    except requests.RequestException as req_err:
        return {"error": "API request failed", "details": str(req_err)}

    except json.JSONDecodeError as json_err:
        return {"error": "Failed to parse AI JSON", "raw": ai_reply}

    except Exception as e:
        return {"error": "Unknown error", "details": str(e)}
