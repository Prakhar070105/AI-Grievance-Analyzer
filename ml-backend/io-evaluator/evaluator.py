import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")

def evaluate_report(complaint, io_report):
    prompt = f"""
You are an AI officer evaluating an investigation report filed by an Investigation Officer (IO) in response to a citizen complaint.

COMPLAINT:
{complaint}

IO REPORT:
{io_report}

TASK:
1. Identify flaws or missing steps in the IO report.
2. Generate a checklist of what should have been done.
3. Give a score out of 10 for the report quality.
4. Suggest whether the case can be closed or needs reinvestigation.

Return the response in strict JSON format like:
{{
  "rating": 7.5,
  "flaws": ["Flaw 1", "Flaw 2"],
  "checklist": ["Step 1", "Step 2"],
  "suggested_status": "Reinvestigate"  // or "Close"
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
        return response.json()['choices'][0]['message']['content']
    except Exception as e:
        return {"error": "Failed to process evaluation", "details": str(e)}
