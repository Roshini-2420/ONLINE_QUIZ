
from flask import Flask, render_template, request

app = Flask(__name__)

questions = [
    {
        "question": "Which language is used for AI?",
        "options": ["Python", "HTML", "CSS", "SQL"],
        "answer": "Python"
    },
    {
        "question": "What does CPU stand for?",
        "options": [
            "Central Processing Unit",
            "Computer Personal Unit",
            "Central Program Utility",
            "Control Processing User"
        ],
        "answer": "Central Processing Unit"
    },
    {
        "question": "Which one is a database?",
        "options": ["Flask", "MySQL", "Python", "HTML"],
        "answer": "MySQL"
    }
]

@app.route("/", methods=["GET", "POST"])
def quiz():
    if request.method == "POST":
        score = 0

        for i, q in enumerate(questions):
            selected = request.form.get(f"q{i}")

            if selected == q["answer"]:
                score += 1

        total = len(questions)

        if score == total:
            feedback = "Excellent! All answers are correct."
        elif score >= 2:
            feedback = "Good job! Keep practising."
        else:
            feedback = "Keep learning and try again."

        return render_template(
            "result.html",
            score=score,
            total=total,
            feedback=feedback
        )

    return render_template("index.html", questions=questions)


if __name__ == "__main__":
    app.run(debug=True)
