from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# In-memory "database" for demo purposes
items = [
    {"id": 1, "name": "Learn Flask", "done": False},
    {"id": 2, "name": "Build an app", "done": False},
]


@app.route("/")
def home():
    return render_template("index.html", items=items)


@app.route("/api/items", methods=["GET"])
def get_items():
    return jsonify(items)


@app.route("/api/items", methods=["POST"])
def add_item():
    data = request.get_json()
    new_id = max((item["id"] for item in items), default=0) + 1
    new_item = {"id": new_id, "name": data.get("name", "Untitled"), "done": False}
    items.append(new_item)
    return jsonify(new_item), 201


@app.route("/api/items/<int:item_id>/toggle", methods=["POST"])
def toggle_item(item_id):
    for item in items:
        if item["id"] == item_id:
            item["done"] = not item["done"]
            return jsonify(item)
    return jsonify({"error": "Item not found"}), 404


@app.route("/api/items/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):
    global items
    items = [item for item in items if item["id"] != item_id]
    return jsonify({"result": "deleted"})


if __name__ == "__main__":
    app.run(debug=True)
