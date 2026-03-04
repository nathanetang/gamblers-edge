from flask import Flask, request, jsonify
from flask_cors import CORS
from importlib import import_module

app = Flask(__name__)
CORS(app)  # allow React → Flask communication

STRATEGY_MAP = {
    'single_deck_hit_17': 'blackjack.single_deck_hit_17',
    'single_deck_stand_17': 'blackjack.single_deck_stand_17',
    'multi_deck_hit_17': 'blackjack.multi_deck_hit_17',
    'multi_deck_stand_17': 'blackjack.multi_deck_stand_17',
    'double_deck_hit_17': 'blackjack.double_deck_hit_17',
    'double_deck_stand_17': 'blackjack.double_deck_stand_17',
}

@app.route("/get_decision", methods=["POST"])
def get_decision():
    data = request.json or {}
    mode = data.get("mode")
    card1 = data.get("card1", "").upper()
    card2 = data.get("card2", "").upper()
    dealer = data.get("dealer", "").upper()

    if mode not in STRATEGY_MAP:
        return jsonify({"error": "Invalid game mode"}), 400

    try:
        module = import_module(STRATEGY_MAP[mode])
        decision = module.get_decision(card1, card2, dealer)
        return jsonify({"decision": decision})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
