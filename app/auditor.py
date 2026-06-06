import requests
import json

API_KEY = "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"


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
            "Authorization": f"Bearer {API_KEY}",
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