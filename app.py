
from flask import Flask, render_template, request, redirect, url_for
import random

app = Flask(__name__)

maqollar = [
    "Mehnatning tagi rohat.",
    "Bilim — kuch.",
    "Yaxshilik qil, dengizga sol.",
    "Bugungi ishni ertaga qo‘yma.",
    "Odob — inson ko‘rki.",
    "Do‘st achitib gapirar, dushman kuldirib.",
    "Kitob — bilim bulog‘i.",
    "Harakatda barakat."
]

@app.route("/")
def bosh_sahifa():
    tasodifiy_maqol = random.choice(maqollar)
    return render_template("index.html", maqol=tasodifiy_maqol, maqollar=maqollar)

@app.route("/yangi", methods=["POST"])
def yangi_maqol():
    yangi = request.form.get("maqol")
    if yangi and yangi.strip():
        maqollar.append(yangi.strip())
    return redirect(url_for("bosh_sahifa"))

if __name__ == "__main__":
    app.run(debug=True)
