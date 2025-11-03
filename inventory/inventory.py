from flask import Flask, request, jsonify
import time

app = Flask(__name__)

@app.route("/inventory/reserve", methods=["POST"])
def reserve_items():
    data = request.get_json()
    items = data.get("items", [])
    print(f"[Inventory] Reserving items: {items}")
    time.sleep(1)

    # jednoduchá kontrola dostupnosti
    # for item in items:
    #     if item.get("quantity", 0) > 5:
    #         return jsonify({"status": "error", "message": "Not enough stock"}), 400

    return jsonify({"status": "OK", "reserved": items})

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy"}), 200

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5001, debug=False)