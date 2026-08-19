from flask import Flask, request, jsonify
import requests
from validate import validate_input, scan_output

app = Flask(__name__)
OLLAMA_URL = "http://localhost:11434/api/generate"

@app.route('/ask', methods=['POST'])
def ask():
    data = request.get_json() or {}
    user_prompt = data.get('prompt', '')

    # 1. Apply Input Security Checks (Layers 1 & 2)
    is_valid, err_msg = validate_input(user_prompt)
    if not is_valid:
        return jsonify({"error": err_msg}), 400

    payload = {
        "model": "llama3",
        "prompt": user_prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload)
        res_json = response.json()
        raw_output = res_json.get('response', '')

        # 2. Apply Output Sanity Inspection (Layer 3)
        sanitized_output = scan_output(raw_output)
        return jsonify({"response": sanitized_output}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(port=5000)