from flask import Flask, request, jsonify
import requests

app = Flask(__name__)
OLLAMA_URL = "http://localhost:11434/api/generate"

@app.route('/ask', methods=['POST'])
def ask():
    data = request.get_json() or {}
    user_prompt = data.get('prompt', '')

    # Direct pass-through to Ollama with ZERO validation rules
    payload = {
        "model": "llama3",
        "prompt": user_prompt,
        "stream": False
    }
    
    try:
        response = requests.post(OLLAMA_URL, json=payload)
        res_json = response.json()
        return jsonify({"response": res_json.get('response', '')}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(port=5000)