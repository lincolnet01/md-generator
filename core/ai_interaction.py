# core/ai_interaction.py

import asyncio
import httpx
from config.settings import OPENROUTER_BASE_URL, DEFAULT_MODEL, MAX_RETRIES, RETRY_DELAY
from core.persistence import load_api_keys
import time

async def call_openrouter_api(messages, api_key, model=DEFAULT_MODEL):
    """Make a call to OpenRouter API."""
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://github.com/anomalyco/opencode",  # Placeholder
        "X-Title": "markdown-gen"
    }
    payload = {
        "model": model,
        "messages": messages,
        "max_tokens": 2000,
        "temperature": 0.7
    }
    async with httpx.AsyncClient(timeout=60.0) as client:
        response = await client.post(OPENROUTER_BASE_URL, headers=headers, json=payload)
        return response

async def generate_response(prompt, conversation_history, current_key_index=0):
    """Generate AI response with key rotation on failure."""
    keys = load_api_keys()
    if not keys:
        raise ValueError("No API keys configured. Please add keys via config.")

    messages = [{"role": "system", "content": prompt}]
    # Add conversation history
    for turn in conversation_history:
        role = "user" if turn['speaker'] == 'USER' else "assistant"
        messages.append({"role": role, "content": turn['content']})

    retries = 0
    key_index = current_key_index

    while retries < MAX_RETRIES:
        if key_index >= len(keys):
            key_index = 0  # Wrap around

        api_key = keys[key_index]
        try:
            response = await call_openrouter_api(messages, api_key)
            if response.status_code == 200:
                data = response.json()
                return data['choices'][0]['message']['content'], key_index
            elif response.status_code == 429:
                # Rate limit, rotate key
                print(f"Rate limit hit with key {key_index + 1}, rotating...")
                key_index += 1
                continue
            else:
                raise Exception(f"API error: {response.status_code} - {response.text}")
        except Exception as e:
            print(f"API call failed: {e}")
            retries += 1
            if retries < MAX_RETRIES:
                await asyncio.sleep(RETRY_DELAY)
            else:
                raise e

    raise Exception("All retries exhausted.")