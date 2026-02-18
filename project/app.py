from flask import Flask, render_template, request
from games.dice_game import DiceGame
import random

app = Flask(__name__)

game = DiceGame()

@app.route("/", methods=["GET", "POST"])
def index():
    message = ""

    if request.method == "POST":
        if "roll_random" in request.form:
            roll = random.randint(2, 12)
        else:
            try:
                roll = int(request.form.get("roll"))
            except (TypeError, ValueError):
                roll = 0

        message = game.play_turn(roll)

    return render_template(
        "dice.html",
        message=message,
        turn=game.turn,
        point=game.point,
        finished=game.finished
    )

@app.route("/new")
def new_game():
    global game
    game = DiceGame()
    return render_template(
        "dice.html",
        message="New game started!",
        turn=game.turn,
        point=game.point,
        finished=game.finished
    )

if __name__ == "__main__":
    app.run(debug=True)
