from flask import Flask, jsonify, request
from flask_cors import CORS
from lcs import build_table, find_lcs

app = Flask(__name__)
CORS(app, resources={
    r"/compare": {
        "origins": ["http://127.0.0.1:5173", "http://localhost:5173"]
    }
})


@app.route("/compare", methods=["POST"])
def compare():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Send a JSON object."}), 400

    before = data.get("before")
    after = data.get("after")

    for name, chords in (("before", before), ("after", after)):
        if not isinstance(chords, list) or not all(
            isinstance(chord, str) and chord.strip() for chord in chords
        ):
            return jsonify({"error": f"{name} must be a list of chord names."}), 400

    dp = build_table(before, after)
    result = find_lcs(before, after, dp)

    return jsonify({"lcs": result, "length": len(result)})


if __name__ == "__main__":
    app.run(debug=True)
