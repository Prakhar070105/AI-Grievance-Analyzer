from flask import Flask, request, jsonify
from evaluator import evaluate_report
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/evaluate', methods=['POST'])
def evaluate():
    data = request.get_json()
    complaint = data.get("complaintText")
    report = data.get("ioReport")

    if not complaint or not report:
        return jsonify({"error": "Missing complaintText or ioReport"}), 400

    result = evaluate_report(complaint, report)

    try:
        return jsonify(eval(result))  # Convert stringified JSON to actual JSON
    except:
        return jsonify({"error": "AI response not in correct JSON format", "raw": result})

if __name__ == '__main__':
    app.run(port=6003)
