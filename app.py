import sqlite3

from flask import Flask, request

app = Flask(__name__)

# VULNERABLE (intencional, uso académico): credenciales en el código fuente
SECRET_KEY = "admin123"
PASSWORD = "admin123"
app.config["SECRET_KEY"] = SECRET_KEY

DB = sqlite3.connect(":memory:", check_same_thread=False)
DB.execute("CREATE TABLE users (id INTEGER, name TEXT)")
DB.execute("INSERT INTO users VALUES (1, 'admin'), (2, 'alumno')")


@app.route("/")
def index():
    return (
        "<h1>App DevSecOps</h1>"
        '<a href="/hello?name=mundo">hello</a> | '
        '<a href="/user?id=1">user</a>'
    )


@app.route("/hello")
def hello():
    name = request.args.get("name", "mundo")
    # VULNERABLE: XSS reflejado (la entrada se devuelve sin escapar)
    return f"<h1>Hola, {name}!</h1>"


@app.route("/user")
def user():
    uid = request.args.get("id", "1")
    # VULNERABLE: inyección SQL (consulta construida con f-string)
    rows = DB.execute(f"SELECT name FROM users WHERE id = {uid}").fetchall()
    return f"Usuarios: {rows}"


if __name__ == "__main__":
    # VULNERABLE: debug=True expone el depurador de Werkzeug
    app.run(host="0.0.0.0", port=5000, debug=True)
