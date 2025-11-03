from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

# Use environment variables for service URLs (defaults for local development)
INVENTORY_URL = os.getenv('INVENTORY_URL', 'http://localhost:5001/inventory/reserve')
PAYMENT_URL = os.getenv('PAYMENT_URL', 'http://localhost:5002/payments')
NOTIFY_URL = os.getenv('NOTIFY_URL', 'http://localhost:5003/notify')

@app.route("/orders", methods=["POST"])
def create_order():
    data = request.get_json()
    items = data.get("items", [])
    user = data.get("user")

    print(f"[Order] New order for {user}: {items}")

    # 1️⃣ Rezervácia v sklade
    try:
        inv_resp = requests.post(INVENTORY_URL, json={"items": items}, timeout=5)
        if inv_resp.status_code != 200:
            return jsonify({"status": "failed", "step": "inventory", "details": inv_resp.json()}), 400
    except requests.exceptions.RequestException as e:
        return jsonify({"status": "failed", "step": "inventory", "details": str(e)}), 500

    # 2️⃣ Platba
    try:
        pay_resp = requests.post(PAYMENT_URL, json={"items": items}, timeout=5)
        if pay_resp.status_code != 200:
            # voliteľne: uvoľniť sklad
            return jsonify({"status": "failed", "step": "payment", "details": pay_resp.json()}), 400
    except requests.exceptions.RequestException as e:
        return jsonify({"status": "failed", "step": "payment", "details": str(e)}), 500

    # 3️⃣ Notifikácia
    try:
        requests.post(NOTIFY_URL, json={"user": user, "message": "Order confirmed"}, timeout=5)
    except requests.exceptions.RequestException as e:
        print(f"[Order] Warning: Notification failed: {e}")

    return jsonify({
        "status": "success",
        "order": {
            "user": user,
            "items": items,
            "inventory": inv_resp.json(),
            "payment": pay_resp.json()
        }
    })

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy"}), 200

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=False)