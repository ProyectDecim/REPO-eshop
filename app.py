from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

PRODUCTOS = [
    {"id": 1, "nombre": "Camiseta", "precio":12.50, "categoria": "Ropa", "emoji":"Sopa"}, 
    {"id": 2, "nombre": "Camiseta", "precio":12.50, "categoria": "Ropa", "emoji":"Sopa"},
    {"id": 3, "nombre": "Camiseta", "precio":12.50, "categoria": "Ropa", "emoji":"Sopa"},
    {"id": 4, "nombre": "Camiseta", "precio":2.50, "categoria": "Ropa", "emoji":"Sopa"}
]
@app.route("/")
def inicio ():
    return render_template("inicio.html", P = PRODUCTOS)

@app.route("/hora")
def hora():
    return f"<h1>Se detiene el tiempo en tu cara: {datetime.now():%H:%M:%S}</h1>"

if __name__ == "__main__":
    app.run(debug=True)
