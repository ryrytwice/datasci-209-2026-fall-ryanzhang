from flask import Flask, render_template, request
app = Flask(__name__)
import pandas as pd
import os
import sqlite3

APP_FOLDER = os.path.dirname(os.path.realpath(__file__))

@app.route('/')
def knicks_final_proj():
    return render_template("knicks_lineup_fit_final_viz.html")

@app.route("/map")
def hello():
    return render_template("index.html")

@app.route("/getData/<int:year>")
def getData(year):
    # Load the CSV file from the static folder, inside the current path
    revenue = pd.read_csv(os.path.join(APP_FOLDER,"static/data/1_Revenues.csv"))

    if year < 1942 or year > 2008:
        return "Error in the year range"

    filteredRevenue = revenue[revenue['Year4']==year][["Name","Year4", "Total Revenue","Population (000)"]]

    # show the post with the given id, the id is an integer
    return filteredRevenue.to_json(orient='records')

@app.route("/ai_players")
def ai():
    return render_template("players20_ai.html")

@app.route("/api")
def api():
    return {'x':2} 

@app.route("/players/count")
def players():
    con = sqlite3.connect("players_20.db")
    cur = con.cursor()
    res = cur.execute("select count(*) from players")
    return {'count': res.fetchone()[0]}

@app.route("/players/get_nationality")
def get_nationality():
    con = sqlite3.connect("players_20.db")
    cur = con.cursor()  
    player = request.args.get('player')
    res = cur.execute(f"select nationality from players where short_name = '{player}'")
    return {'nationality': res.fetchone()[0]}

@app.route("/knicks")
def lineups_html():
    return render_template("knicks_lineup_fit_altair_spacing.html")

@app.route("/final_project_Knicks_swaps")
def knicks_final_proj():
    return render_template("knicks_lineup_fit_final_viz.html")

if __name__ == '__main__':
    app.run()
