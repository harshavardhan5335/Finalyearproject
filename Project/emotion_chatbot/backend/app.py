from flask import Flask, request, jsonify, send_from_directory
from emotion_detector import detect_emotion
import subprocess

app = Flask(__name__)

# ✅ ADD THIS PART HERE
@app.route("/")
def home():
    return send_from_directory("static", "index.html")

SYSTEM_PROMPT = """
You are an emotion-only AI chatbot.
You must ONLY talk about emotions and feelings.
Do NOT give advice, facts, or solutions.
"""

REDIRECT_MSG = "I’m here only to talk about emotions. How are you feeling right now?"

CRISIS_WORDS = ["kill myself", "end it all", "no reason to live"]

def crisis_check(text):
    return any(word in text.lower() for word in CRISIS_WORDS)

def ask_llm(prompt):
    result = subprocess.run(
        ["ollama", "run", "mistral", prompt],
        capture_output=True,
        text=True
    )
    return result.stdout.strip()

# ✅ CHAT ROUTE (ALREADY EXISTS)
@app.route("/chat", methods=["POST"])
def chat():
    text = request.json["message"]

    if crisis_check(text):
        return jsonify({
            "reply": "I’m really sorry you’re feeling this much pain. You don’t have to go through this alone."
        })

    emotion, confidence = detect_emotion(text)

    if confidence < 0.4:
        return jsonify({"reply": REDIRECT_MSG})

    prompt = SYSTEM_PROMPT + "\nUser: " + text + "\nAssistant:"
    reply = ask_llm(prompt)

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
