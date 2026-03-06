import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

load_dotenv()  # Load HF_TOKEN from .env

client = InferenceClient(
    provider="fireworks-ai",
    api_key=os.environ["HF_API_TOKEN"]
)

response = client.chat.completions.create(
    model="meta-llama/Llama-3.1-8B-Instruct",
    messages=[
        {"role": "user", "content": "What is the capital of France?"}
    ]
)

print("✅ Response:", response.choices[0].message.content)
