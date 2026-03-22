from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app)

FILE = "scores.json"

# Create file if not exists
if not os.path.exists(FILE):
    with open(FILE, "w") as f:
        json.dump([], f)

def load_scores():
    with open(FILE, "r") as f:
        return json.load(f)

def save_scores(scores):
    with open(FILE, "w") as f:
        json.dump(scores, f, indent=4)

@app.route("/score", methods=["POST"])
def add_score():
    data = request.json

    scores = load_scores()
    scores.append(data)

    save_scores(scores)

    return jsonify({"message": "Score saved!"})

@app.route("/leaderboard", methods=["GET"])
def leaderboard():
    scores = load_scores()

    # Sort by moves, then time
    scores = sorted(scores, key=lambda x: (x["moves"], x["time"]))

    return jsonify(scores[:5])

if __name__ == "__main__":
    app.run(debug=True)