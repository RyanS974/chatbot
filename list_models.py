# list openai models

from openai import OpenAI
import os

# initialize OpenRouter client
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ.get("OPENROUTER_API_KEY"),
    default_headers={
        "HTTP-Referer": "http://localhost",
        "X-Title": "Basic OpenRouter ChatBot",
    }
)

# list all models
models = client.models.list()

# print the ID of each model
for model in models:
    print(model.id)

