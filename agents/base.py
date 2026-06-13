import time
from openai import RateLimitError
from utils.azure_client import get_client, get_deployment

def run_agent(system_prompt: str, user_message: str) -> str:
    client = get_client()
    for attempt in range(6):
        try:
            response = client.chat.completions.create(
                model=get_deployment(),
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message},
                ],
                temperature=0.3,
            )
            return response.choices[0].message.content.strip()
        except RateLimitError:
            if attempt < 5:
                wait = 30 * (attempt + 1)
                time.sleep(wait)
            else:
                raise
