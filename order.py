from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

INVENTORY_URL = "http://localhost:5001/inventory/reserve"
PAYMENT_URL = "http://localhost:5002/payments"
NOTIFY_URL = "http://localhost:5003/notify"

@app.route("/orders", methods=["POST"])
def create_order():
    data = request.get_json()
    items = data.get("items", [])
    user = data.get("user")
    amount = data.get("amount", 0)

    print(f"[Order] New order for {user}: {items}, total {amount}€")

    # 1️⃣ Rezervácia v sklade
    inv_resp = requests.post(INVENTORY_URL, json={"items": items})
    if inv_resp.status_code != 200:
        return jsonify({"status": "failed", "step": "inventory", "details": inv_resp.json()}), 400

    # 2️⃣ Platba
    pay_resp = requests.post(PAYMENT_URL, json={"amount": amount})
    if pay_resp.status_code != 200:
        # voliteľne: uvoľniť sklad
        return jsonify({"status": "failed", "step": "payment", "details": pay_resp.json()}), 400

    # 3️⃣ Notifikácia
    requests.post(NOTIFY_URL, json={"user": user, "message": "Order confirmed"})

    return jsonify({
        "status": "success",
        "order": {
            "user": user,
            "items": items,
            "amount": amount,
            "inventory": inv_resp.json(),
            "payment": pay_resp.json()
        }
    })

if __name__ == "__main__":
    app.run(port=5000)
