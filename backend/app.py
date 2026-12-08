import re
import sqlite3
from flask import Flask, request, jsonify, session
from werkzeug.security import generate_password_hash, check_password_hash
from database import init_db, get_connection, senha_forte, validar_cpf, email_valido

app = Flask(__name__)
app.secret_key = "chave-local-projeto-consultorio"
init_db()


@app.route("/api/registrar", methods=["POST"])
def registrar():
    dados = request.get_json() or {}
    nome = (dados.get("nome") or "").strip()
    email = (dados.get("email") or "").strip().lower()
    senha = dados.get("senha") or ""

    if not nome or not email or not senha:
        return jsonify({"erro": "Preencha nome, e-mail e senha."}), 400
    if not email_valido(email):
        return jsonify({"erro": "Formato de e-mail inválido."}), 400
    if not senha_forte(senha):
        return jsonify({"erro": "A senha deve ter pelo menos 8 caracteres, maiúscula, minúscula, número e símbolo."}), 400

    try:
        conn = get_connection()
        conn.execute(
            "INSERT INTO usuarios (nome, email, senha_hash) VALUES (?, ?, ?)",
            (nome, email, generate_password_hash(senha))
        )
        conn.commit()
        conn.close()
        return jsonify({"mensagem": "Utilizador registado com sucesso."}), 201
    except sqlite3.IntegrityError:
        return jsonify({"erro": "Este e-mail já está registado."}), 409


@app.route("/api/login", methods=["POST"])
def login():
    dados = request.get_json() or {}
    email = (dados.get("email") or "").strip().lower()
    senha = dados.get("senha") or ""

    if not email or not senha:
        return jsonify({"erro": "Informe e-mail e senha."}), 400

    conn = get_connection()
    user = conn.execute("SELECT * FROM usuarios WHERE email = ?", (email,)).fetchone()
    conn.close()

    if not user or not check_password_hash(user["senha_hash"], senha):
        return jsonify({"erro": "E-mail ou senha inválidos."}), 401

    session["usuario_id"] = user["id"]
    session["usuario_nome"] = user["nome"]
    return jsonify({"mensagem": "Login efetuado.", "usuario": user["nome"]})


@app.route("/api/pacientes", methods=["GET", "POST"])
def pacientes():
    if "usuario_id" not in session:
        return jsonify({"erro": "Acesso negado. Faça login primeiro."}), 401

    conn = get_connection()

    if request.method == "GET":
        lista = conn.execute("SELECT id, nome, cpf, email, telefone FROM pacientes ORDER BY id DESC").fetchall()
        conn.close()
        return jsonify([dict(p) for p in lista])

    dados = request.get_json() or {}
    nome = (dados.get("nome") or "").strip()
    cpf_limpo = re.sub(r"\D", "", dados.get("cpf") or "")
    email = (dados.get("email") or "").strip().lower()
    telefone = re.sub(r"\D", "", dados.get("telefone") or "")

    if not nome or not cpf_limpo or not email or not telefone:
        conn.close()
        return jsonify({"erro": "Todos os campos obrigatórios devem ser preenchidos."}), 400
    if not validar_cpf(cpf_limpo):
        conn.close()
        return jsonify({"erro": "CPF inválido. Verifique os dígitos."}), 400
    if not email_valido(email):
        conn.close()
        return jsonify({"erro": "E-mail inválido."}), 400
    if len(telefone) < 10:
        conn.close()
        return jsonify({"erro": "Telefone inválido."}), 400

    try:
        conn.execute(
            "INSERT INTO pacientes (nome, cpf, email, telefone) VALUES (?, ?, ?, ?)",
            (nome, cpf_limpo, email, telefone)
        )
        conn.commit()
        conn.close()
        return jsonify({"mensagem": "Paciente cadastrado com sucesso."}), 201
    except sqlite3.IntegrityError:
        conn.close()
        return jsonify({"erro": "Já existe paciente com este CPF ou e-mail."}), 409

from pathlib import Path
from flask import send_from_directory

FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"


@app.route("/")
def home():
    return send_from_directory(FRONTEND_DIR, "index.html")
if __name__ == "__main__":
    app.run(debug=True, port=5000)