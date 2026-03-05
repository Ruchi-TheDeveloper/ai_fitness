from flask import Flask, render_template, request
from bmi import calculate_bmi
from workout import get_workout
from diet import get_diet

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/result", methods=["POST"])
def result():

    weight = float(request.form["weight"])
    height = float(request.form["height"])
    goal = request.form["goal"]
    diet_type = request.form["diet"]

    bmi, category = calculate_bmi(weight, height)

    workout_plan = get_workout(goal)
    diet_plan = get_diet(diet_type)

    return render_template(
        "result.html",
        bmi=bmi,
        category=category,
        workout=workout_plan,
        diet=diet_plan
    )

if __name__ == "__main__":
    app.run(debug=True)
