from flask import Flask, render_template, request
from flask import redirect, session, url_for
import sqlite3

app = Flask(__name__)
app.secret_key = "secret_key"
import joblib
model=joblib.load("final_ensemble_model.pkl")
scalar=joblib.load("scaler.pkl")
# ---------------------------
# DATABASE CONNECTION
# ---------------------------
def get_db():
    conn = sqlite3.connect("users.db")
    conn.row_factory = sqlite3.Row
    return conn

# ---------------------------
# CREATE TABLE
# ---------------------------
def create_table():
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT
        )
    ''')
    conn.commit()
    conn.close()

create_table()

# ---------------------------
# REGISTER
# ---------------------------
@app.route("/")
def index():
    return render_template("index.html")
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        try:
            conn = get_db()
            conn.execute("INSERT INTO users (username, password) VALUES (?, ?)",
                         (username, password))
            conn.commit()
            conn.close()
            return redirect("/login")
        except:
            return "Username already exists!"

    return render_template("register.html")

# ---------------------------
# LOGIN
# ---------------------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = get_db()
        user = conn.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        ).fetchone()
        conn.close()

        if user:
            session["user"] = username
            return redirect("/home")
        else:
            return "Invalid Credentials!"

    return render_template("login.html")

# ---------------------------
# HOME PAGE
# ---------------------------
@app.route("/home")
def home():
    if "user" in session:
        return render_template("home.html", user=session["user"])
    return redirect("/login")

# ---------------------------
# LOGOUT
# ---------------------------
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/login")

# ---------------------------
# RUN APP
# ---------------------------
@app.route("/prediction")
def prediction():
    return render_template("prediction.html")

import pickle
import numpy as np
import pandas as pd
model = pickle.load(open('stacking_model_final.pkl', 'rb'))
scaler = pickle.load(open('scaler_final.pkl', 'rb'))
columns = pickle.load(open('columns_final.pkl', 'rb'))
label_encoder = pickle.load(open('label_encoder_final.pkl', 'rb'))
from flask import Flask, request, jsonify
@app.route("/prediction1", methods=["POST"])
def prediction1():
    try:
        data = request.form.to_dict()  # input JSON

        # Convert to DataFrame
        input_df = pd.DataFrame([data])

        # Align columns
        input_df = input_df.reindex(columns=columns, fill_value=0)

        # Scale
        input_scaled = scaler.transform(input_df)

        # Predict
        prediction = model.predict(input_scaled)
        result = label_encoder.inverse_transform(prediction)

        return render_template("prediction.html", result=result[0])

    except Exception as e:
        return render_template("prediction.html",result= str(e))

if __name__ == "__main__":
    app.run(debug=True)