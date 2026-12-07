import csv
from datetime import datetime
from pathlib import Path
from flask import Flask, render_template, request, url_for, redirect 

app = Flask(__name__) 
SIGNUPS_FILE = Path(__file__).parent / "signups.csv"

EVENTS = [
    {"title": "Brasaween", "type": "party", "date": "November 6th", "place": "Place: TBD",
     "description": "The best halloween party at Temple"},
    {"title": "Game night", "type": "game", "date": "November 20th", "place": "Student Center",
     "description": "Come join us at BRASA for some fun time"},
    {"title": "SaudaDay", "type": "food", "date": "November 30th", "place": "Place: TBD",
     "description": "Brazilian food, games and much more"},
]

E_BOARD = [
    {"name": "Renata", "role": "President","photo": "renata.png"},
    {"name": "Raphaela", "role": "Vice President","photo": "raphaela.png"},
    {"name": "Hanna", "role": "Vice President Human Resources","photo": "hanna.png"},
    {"name": "Julia", "role": "Vice President Events","photo":"julia.png"},
    {"name": "Eduarda", "role": "Vice President Operations","photo":"eduarda.png"},
]

@app.route("/")
def homePage():
    return render_template("index.html", events=EVENTS, members=E_BOARD, joined=request.args.get("joined")=="1")

@app.route("/join", methods=["POST"])
def join():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    if name and email:
        is_new = not SIGNUPS_FILE.exists()
        with SIGNUPS_FILE.open("a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            if is_new:
                writer.writerow(["date", "name", "email"])
            writer.writerow([datetime.now().isoformat(timespec="seconds"), name, email])
    return redirect(url_for("homePage", joined=1) + "#join")

if __name__ == "__main__":
    app.run(debug=True)
    