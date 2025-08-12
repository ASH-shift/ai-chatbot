from dotenv import load_dotenv
from huggingface_hub import InferenceClient
import os

# Load API key
load_dotenv()
api_key = os.getenv("HUGGINGFACEHUB_API_TOKEN")
if not api_key:
    raise ValueError("API key not found in .env file")

client = InferenceClient(api_key=api_key)

# Track conversation history
messages = []

print("🤖 AI Chatbot (type 'exit' to quit)\n")
while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Bot: Goodbye! 👋")
        break

    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
        messages=messages,
        max_tokens=200
    )

    bot_reply = response.choices[0].message["content"]
    print("Bot:", bot_reply)

    messages.append({"role": "assistant", "content": bot_reply})
