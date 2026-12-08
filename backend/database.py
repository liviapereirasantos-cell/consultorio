import re
import sqlite3
from werkzeug.security import generate_password_hash

DB_PATH = "consultorio.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            senha_hash TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pacientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            cpf TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL UNIQUE,
            telefone TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS consultas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            paciente_id INTEGER NOT NULL,
            data_hora TEXT NOT NULL,
            observacoes TEXT,
            FOREIGN KEY (paciente_id) REFERENCES pacientes (id)
        )
    """)

    cursor.execute("SELECT id FROM usuarios WHERE email = ?", ("admin@consultorio.com",))
    if not cursor.fetchone():
        cursor.execute(
            "INSERT INTO usuarios (nome, email, senha_hash) VALUES (?, ?, ?)",
            ("Recepcionista", "admin@consultorio.com", generate_password_hash("Admin@123"))
        )

    conn.commit()
    conn.close()


def senha_forte(senha: str) -> bool:
    if not senha or len(senha) < 8:
        return False
    tem_maiuscula = re.search(r"[A-Z]", senha) is not None
    tem_minuscula = re.search(r"[a-z]", senha) is not None
    tem_numero = re.search(r"\d", senha) is not None
    tem_simbolo = re.search(r"[^A-Za-z0-9]", senha) is not None
    return tem_maiuscula and tem_minuscula and tem_numero and tem_simbolo


def validar_cpf(cpf: str) -> bool:
    numeros = re.sub(r"\D", "", cpf or "")
    if len(numeros) != 11 or numeros == numeros[0] * 11:
        return False

    soma1 = sum(int(numeros[i]) * (10 - i) for i in range(9))
    dig1 = (soma1 * 10) % 11
    dig1 = 0 if dig1 == 10 else dig1

    soma2 = sum(int(numeros[i]) * (11 - i) for i in range(10))
    dig2 = (soma2 * 10) % 11
    dig2 = 0 if dig2 == 10 else dig2

    return int(numeros[9]) == dig1 and int(numeros[10]) == dig2


def email_valido(email: str) -> bool:
    return bool(re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", (email or "").strip()))