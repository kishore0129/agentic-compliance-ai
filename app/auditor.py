import os
import json
import requests

from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")


def auditor_agent(policy_text, regulations):

    prompt = f"""
    You are a financial compliance auditor AI.

    Regulations:
    {regulations}

    Policy:
    {policy_text}

    Find:
    1. Compliance violations
    2. Risk level
    3. Recommendations

    Return clear bullet points.
    """

    response = requests.post(
        url="https://openrouter.ai/api/v1/chat/completions",

        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        },

        data=json.dumps({
            "model": "openai/gpt-3.5-turbo",

            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        })
    )

    result = response.json()

    return result["choices"][0]["message"]["content"]