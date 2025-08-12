from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import os
from dotenv import load_dotenv

load_dotenv()

HF_API_KEY = os.getenv("HF_API_KEY") or "<YOUR_HF_KEY_HERE>"
MODEL_NAME = "google/flan-t5-base"

app = Flask(__name__)
CORS(app)

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    prompt = data.get("prompt", "").strip()
    if not prompt:
        return jsonify({"error": "Prompt is empty"}), 400

    headers = {
        "Authorization": f"Bearer {HF_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {"inputs": prompt}

    response = requests.post(
        f"https://api-inference.huggingface.co/models/{MODEL_NAME}",
        headers=headers,
        json=payload
    )
    if response.status_code != 200:
        return jsonify({"error": response.text}), response.status_code

    result = response.json()
    output = result[0].get("generated_text") if isinstance(result, list) else str(result)
    return jsonify({"answer": output})

if __name__ == "__main__":
    app.run(port=5000, debug=True)
