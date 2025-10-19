from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/inventory/reserve", methods=["POST"])
def reserve_items():
    data = request.get_json()
    items = data.get("items", [])
    #print(f"[Inventory] Reserving items: {items}")

    # jednoduchá kontrola dostupnosti
    for item in items:
        if item.get("quantity", 0) > 5:
            return jsonify({"status": "error", "message": "Not enough stock"}), 400

    return jsonify({"status": "OK", "reserved": items})

if __name__ == "__main__":
    app.run(port=5001)
