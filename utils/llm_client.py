import os
from huggingface_hub import InferenceClient

HF_API_TOKEN = os.getenv("HF_API_TOKEN")
if not HF_API_TOKEN:
    raise Exception("❌ HF_TOKEN environment variable not found.")

client = InferenceClient(
    provider="fireworks-ai",  # or "auto" or your preferred provider
    api_key=HF_API_TOKEN,
)

def run_chat_completion(model_name, messages):
    """
    Run a chat completion using Hugging Face InferenceClient.

    Args:
        model_name (str): The HF model ID.
        messages (list): List of dicts with 'role' and 'content', e.g.:
                         [{"role": "system", "content": "You are an assistant."},
                          {"role": "user", "content": "Hello"}]

    Returns:
        str: The assistant's reply text.
    """
    response = client.chat.completions.create(
        model=model_name,
        messages=messages
    )
    return response.choices[0].message.content
