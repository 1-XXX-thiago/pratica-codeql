# EXEMPLO VULNERAVEL, somente para estudo. Nao publicar na internet.
import sqlite3
from flask import Flask, request

app = Flask(__name__)

@app.route("/usuario")
def usuario():
    nome = request.args.get("nome")
    db = sqlite3.connect("app.db")
    sql = "SELECT * FROM users WHERE username = '" + nome + "'"
    return str(db.execute(sql).fetchall())
