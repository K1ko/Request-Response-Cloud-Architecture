from flask import Flask, request, jsonify
import random
import time

app = Flask(__name__)

@app.route("/payments", methods=["POST"])
def process_payment():
    data = request.get_json()
    amount = data.get("amount")
    print(f"[Payment] Processing payment: {amount}€")

    # simulujeme dlhšie spracovanie
    time.sleep(2)

    if random.random() < 0.2:  # 20 % šanca zlyhania
        return jsonify({"status": "error", "message": "Payment declined"}), 400

    return jsonify({"status": "success", "transaction_id": random.randint(1000,9999)})

if __name__ == "__main__":
    app.run(port=5002)
