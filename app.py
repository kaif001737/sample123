from flask import Flask, render_template, request, jsonify
import firebase_admin
from firebase_admin import credentials, firestore

app = Flask(__name__)

# Initialize Firebase
cred = credentials.Certificate("firebase_config.json")
firebase_admin.initialize_app(cred)

db = firestore.client()

# Home route
@app.route("/")
def index():
    return render_template("index.html")

# Add data
@app.route("/add", methods=["POST"])
def add_data():
    data = request.json

    name = data.get("name")
    email = data.get("email")

    doc_ref = db.collection("users").add({
        "name": name,
        "email": email
    })

    return jsonify({"message": "Data added successfully!"})

# Get data
@app.route("/get", methods=["GET"])
def get_data():
    users = db.collection("users").stream()

    data = []
    for user in users:
        data.append(user.to_dict())

    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)