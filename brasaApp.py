from flask import Flask, render_template

app = Flask(__name__)

EVENTS = [
    {"title": "Brasaween", "date": "November 6th", "place": "TBD",
     "description": "The best halloween party at Temple"},
    {"title": "Game night", "date": "November 20th", "place": "Student Center",
     "description": "Come join us at BRASA for some fun"},
    {"title": "SaudaDay", "date": "November 30th", "place": "TBD",
     "description": "Brazilian food, games and much fun"},
]

MEMBERS = [
    {"name": "Renata", "role": "President"},
    {"name": "Raphaela", "role": "Vice President"},
    {"name": "Hanna", "role": "Communication"},
]

@app.route("/")
def homePage():
    return render_template("index.html", events=EVENTS, members=MEMBERS)

if __name__ == "__main__":
    app.run(debug=True)
    