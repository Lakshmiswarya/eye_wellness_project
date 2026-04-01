import requests

API_KEY = "your_api_key_here"

def get_wellness_advice(status):
    prompt = f"""
    User eye condition: {status}
    Suggest short eye wellness tips.
    """

    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "claude-3.5-sonnet",
            "messages": [{"role": "user", "content": prompt}]
        }
    )

    return response.json()['choices'][0]['message']['content']