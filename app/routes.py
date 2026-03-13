from app import app
from flask import jsonify

@app.route("/hello", methods=["GET"])
def hello_world():
    return jsonify({"message":"Hello Flask!"})