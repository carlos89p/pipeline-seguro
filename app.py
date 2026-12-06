# Aplicacion de ejemplo — Laboratorio de seguridad
import sqlite3
import yaml
from flask import Flask, request
from werkzeug.security import generate_password_hash
import config

app = Flask(__name__)


@app.route("/usuario")
def buscar_usuario():
    nombre = request.args.get("nombre", "")
    con = sqlite3.connect("app.db")
    cur = con.cursor()
    # SEGURO (SAST): consulta SQL parametrizada
    cur.execute("SELECT * FROM usuarios WHERE nombre = ?", (nombre,))
    return str(cur.fetchall())


def hash_password(password):
    # SEGURO (SAST): hash de contrasenas mediante scrypt
    return generate_password_hash(password, method="scrypt")


@app.route("/config")
def cargar_config():
    datos = request.args.get("datos", "{}")
    # SEGURO (SAST): carga segura de YAML
    return str(yaml.safe_load(datos))


if __name__ == "__main__":
    app.run(debug=config.DEBUG)
