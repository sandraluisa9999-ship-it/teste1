from flask import Flask, render_template
import os
import sqlite3

app = Flask(__name__)

DB_NAME = "database.db"

def init_db():
    if not os.path.exists(DB_NAME):
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        # Criação de tabelas básicas
        cursor.execute("CREATE TABLE IF NOT EXISTS vendas (id INTEGER PRIMARY KEY, descricao TEXT, valor REAL)")
        cursor.execute("CREATE TABLE IF NOT EXISTS despesas (id INTEGER PRIMARY KEY, descricao TEXT, valor REAL)")
        cursor.execute("CREATE TABLE IF NOT EXISTS clientes (id INTEGER PRIMARY KEY, nome TEXT, email TEXT)")
        conn.commit()
        conn.close()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/vendas")
def vendas():
    return render_template("vendas.html")

@app.route("/despesas")
def despesas():
    return render_template("despesas.html")

@app.route("/clientes")
def clientes():
    return render_template("clientes.html")

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
