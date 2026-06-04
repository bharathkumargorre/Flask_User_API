from flask import Flask, request, jsonify

app = Flask(__name__)

users = {
    1: {"name": "John", "email": "john@example.com"}
}

@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users)

@app.route('/users', methods=['POST'])
def add_user():
    data = request.json
    new_id = max(users.keys()) + 1 if users else 1

    users[new_id] = {
        "name": data["name"],
        "email": data["email"]
    }

    return jsonify({"message": "User added"}), 201

@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404

    data = request.json

    users[user_id] = {
        "name": data["name"],
        "email": data["email"]
    }

    return jsonify({"message": "User updated"})

@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404

    del users[user_id]

    return jsonify({"message": "User deleted"})

if __name__ == '__main__':
    app.run(debug=True)