from flask import Flask, request, jsonify
import random
import time

app = Flask(__name__)

@app.route("/payments", methods=["POST"])
def process_payment():
    data = request.get_json()
    items = data.get("items", [])
    total_price = 0

    for item in items:
        price = item.get("price", 0) * item.get("quantity", 0)
        total_price += price
    #print(f"[Payment] Processing payment: {total_price}€")
    print(f"[Payment] Processing payment: {total_price}€")
    # simulujeme dlhšie spracovanie
    #time.sleep(2)

    # if random.random() < 0.2:  # 20 % šanca zlyhania
    #     return jsonify({"status": "error", "message": "Payment declined"}), 400

    return jsonify({"status": "success", "transaction_id": random.randint(1000,9999)})

if __name__ == "__main__":
    app.run(port=5002)
