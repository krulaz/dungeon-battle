"""Входна точка - уеб сървър с Flask. Стартирай с: python app.py"""
from flask import Flask, render_template, request, redirect, url_for
from game import Game

app = Flask(__name__)
game = None     # текущата игра (за курсова работа е напълно достатъчно)


@app.route("/")
def index():
    return render_template("index.html", game=game)


@app.route("/start", methods=["POST"])
def start():
    global game
    name = request.form.get("name", "").strip() or "Безименен"
    game = Game(name)
    return redirect(url_for("index"))


@app.route("/action", methods=["POST"])
def action():
    if game:
        game.play_turn(request.form.get("action"))
    return redirect(url_for("index"))


@app.route("/restart", methods=["POST"])
def restart():
    global game
    game = None
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
