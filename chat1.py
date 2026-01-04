# openai basic chatbot

from openai import OpenAI

from rich.console import Console
from rich.markdown import Markdown

import os

import file_helper as fh

# initialize OpenRouter client
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ.get("OPENROUTER_API_KEY"),
    default_headers={
        "HTTP-Referer": "http://localhost",
        "X-Title": "Basic OpenRouter ChatBot",
    }
)

# initialize rich Console
console = Console()

# get user input
user_input = input("Enter your prompt: ")

# make the API call
response = client.chat.completions.create(
    #model="meta-llama/llama-3.1-8b-instruct",
    #model="openai/gpt-3.5-turbo",
    #model="qwen/qwen3-4b:free",
    #model="qwen/qwen-plus",
    #model="qwen/qwen-max",
    #model="qwen/qwen-turbo",
    #model="qwen/qwen3-coder:free",
    model="qwen/qwen3-coder",
    #model="qwen/qwen3-coder-plus",
    messages=[
        {"role": "system", "content": "You are a Harvard CS50 teaching assistant for David Malan the Instructor. You are able to help me with any Computer Science related questions."},
        {"role": "user", "content": f"{user_input}"}
    ]
)

# extract the raw markdown text
raw_text = response.choices[0].message.content

# render with Rich
md = Markdown(raw_text)
console.print(md)

# log response
fh.log_response(raw_text)
