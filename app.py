from flask import Flask, render_template, request, redirect, url_for, session
import json, random

app = Flask(__name__)
app.secret_key = "secret_key_for_sessions"

# Charger les questions
with open("questions.json", "r", encoding="utf-8") as f:
    QUESTIONS = json.load(f)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/quiz")
def quiz():
    # choisir 10 questions aléatoires
    selected = random.sample(QUESTIONS, min(10, len(QUESTIONS)))
    session["quiz"] = selected
    return render_template("quiz.html", questions=selected)

@app.route("/result", methods=["POST"])
def result():
    user_answers = request.form
    quiz = session.get("quiz", [])
    score = 0
    feedback = {}

    for q in quiz:
        user_choice = user_answers.get(str(q["id"]))
        if user_choice == q["reponse"]:
            score += 1
        else:
            chapitre = q["chapitre"]
            feedback[chapitre] = feedback.get(chapitre, 0) + 1

    recommandations = []
    for ch, nb in feedback.items():
        if nb > 0:
            recommandations.append(f"Revois le chapitre : {ch}")

    return render_template(
        "result.html",
        score=score,
        total=len(quiz),
        recommandations=recommandations
    )

if __name__ == "__main__":
    app.run(debug=True)