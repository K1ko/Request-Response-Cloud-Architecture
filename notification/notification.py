from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/notify", methods=["POST"])
def notify():
    data = request.get_json()
    user = data.get("user")
    print(f"[Notification] Sending confirmation to {user}")
    return jsonify({"status": "sent"})

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy"}), 200

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5003, debug=False)
