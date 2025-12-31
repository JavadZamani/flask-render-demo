from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({"message": "Hello from Render! 🚀"})

@app.route('/echo', methods=['POST'])
def echo():
    data = request.get_json()
    if not data or 'message' not in data:
        return jsonify({"error": "Missing 'message' in JSON body"}), 400
    return jsonify({
        "received": data["message"],
        "length": len(data["message"])
    })

# Required for Render deployment
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)