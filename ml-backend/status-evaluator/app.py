from flask import Flask, request, jsonify
from flask_cors import CORS
from evaluator import evaluate_petition

app = Flask(__name__)
CORS(app)

@app.route('/evaluate-status', methods=['POST'])
def evaluate_status():
    data = request.get_json()
    claims = data.get("claims", [])
    ipc_sections = data.get("ipc_sections", [])
    flaws = data.get("flaws", [])
    rating = data.get("rating", 0)

    result = evaluate_petition(claims, ipc_sections, flaws, rating)

    try:
        return jsonify(eval(result))
    except:
        return jsonify({"error": "AI did not return proper JSON", "raw": result})

if __name__ == '__main__':
    print("✅ Status Evaluator running on http://localhost:6005")
    app.run(port=6005)

