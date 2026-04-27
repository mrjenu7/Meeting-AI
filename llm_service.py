import requests

API_URL = "https://openrouter.ai/api/v1/chat/completions"
API_KEY = "your_api_key_here"

def analyze_meeting(text):

    prompt = f"""
You are an AI meeting assistant.

Analyze this meeting transcript:

{text}

Provide:
1. Short summary
2. Key discussion points
3. Action items (with owners if possible)
4. Important decisions

Keep it structured and clear.
"""

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "openai/gpt-4o-mini",
        "messages": [{"role": "user", "content": prompt}]
    }

    response = requests.post(API_URL, headers=headers, json=payload)
    result = response.json()

    return result["choices"][0]["message"]["content"]