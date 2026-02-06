from flask import Flask, request, jsonify, send_file, send_from_directory
from flask_cors import CORS
from groq import Groq
from dotenv import load_dotenv
import wikipedia
import os

load_dotenv()

app = Flask(__name__)
CORS(app)

client = Groq(api_key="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")

@app.route("/")
def home():
    return send_from_directory(".", "index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message")

    wiki_context = ""

    try:
        wiki_context = wikipedia.summary(user_message, sentences=2)
    except wikipedia.exceptions.DisambiguationError as e:
        wiki_context = wikipedia.summary(e.options[0], sentences=2)
    except Exception:
        wiki_context = ""

    prompt = f"""
User question: {user_message}

Wikipedia info (if available):
{wiki_context}
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": "You are a helpful AI chatbot. Use Wikipedia info if provided."},
            {"role": "user", "content": prompt}
        ]
    )

    return jsonify({
        "reply": response.choices[0].message.content
    })

if __name__ == "__main__":
    app.run(debug=True)


