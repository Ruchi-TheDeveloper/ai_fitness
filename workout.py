def get_workout(goal):

    if goal == "weight_loss":
        return [
        "Jump rope - 10 min",
        "Running - 20 min",
        "Plank - 3 sets",
        "Squats - 3 sets"
        ]

    elif goal == "muscle_gain":
        return [
        "Pushups - 4 sets",
        "Pullups - 3 sets",
        "Dumbbell curls - 3 sets",
        "Bench press - 4 sets"
        ]

    else:
        return [
        "Walking - 20 min",
        "Yoga - 15 min",
        "Stretching - 10 min"
        ]
