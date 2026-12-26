# backend/app.py
import os
from flask import Flask, jsonify, request, render_template
from backend.game import Game

# chess/frontend folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")

app = Flask(
    __name__,
    template_folder=FRONTEND_DIR,   # index.html is directly in frontend/
    static_folder=FRONTEND_DIR,     # style.css and js/ are in frontend/ too
    static_url_path="/static",      # URLs still start with /static/
)

game = Game()


def state():
    grid = []
    for r in range(8):
        row = []
        for c in range(8):
            p = game.board.get(r, c)
            row.append(None if p is None else
                       {"type": type(p).__name__, "color": p.color})
        grid.append(row)
    return {"board": grid, "turn": game.turn, "status": game.status()}


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/state")
def get_state():
    return jsonify(state())


@app.route("/api/moves")
def get_moves():
    r = int(request.args["row"])
    c = int(request.args["col"])
    targets = [list(m.to_pos) for m in game.legal_moves_from(r, c)]
    return jsonify(targets)


@app.route("/api/move", methods=["POST"])
def post_move():
    data = request.get_json()
    ok = game.make_move(tuple(data["from"]), tuple(data["to"]))
    return jsonify({"ok": ok, **state()})


@app.route("/api/undo", methods=["POST"])
def post_undo():
    ok = game.undo()
    return jsonify({"ok": ok, **state()})


@app.route("/api/reset", methods=["POST"])
def post_reset():
    global game
    game = Game()
    return jsonify(state())


if __name__ == "__main__":
    app.run(debug=True)