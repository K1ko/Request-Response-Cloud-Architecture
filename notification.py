from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/notify", methods=["POST"])
def notify():
    data = request.get_json()
    user = data.get("user")
    print(f"[Notification] Sending confirmation to {user}")
    return jsonify({"status": "sent"})

if __name__ == "__main__":
    app.run(port=5003)
