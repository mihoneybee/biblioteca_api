# Desenvolvido por: Mel Isis Costa Silva
from datetime import datetime, timedelta, timezone
from functools import wraps

import jwt
from flask import Blueprint, current_app, jsonify, request
from werkzeug.security import check_password_hash, generate_password_hash

from database import get_connection

auth_bp = Blueprint("auth", __name__)


def gerar_token(usuario):
    payload = {
        "sub": str(usuario["id"]),
        "email": usuario["email"],
        "perfil": usuario["perfil"],
        "exp": datetime.now(timezone.utc) + timedelta(hours=8),
    }
    return jwt.encode(payload, current_app.config["JWT_SECRET"], algorithm="HS256")


def extrair_usuario():
    cabecalho = request.headers.get("Authorization", "")
    if not cabecalho.startswith("Bearer "):
        return None, (jsonify({"sucesso": False, "erro": "Token não informado"}), 401)

    token = cabecalho.split(" ", 1)[1]
    try:
        payload = jwt.decode(token, current_app.config["JWT_SECRET"], algorithms=["HS256"])
    except jwt.InvalidTokenError:
        return None, (jsonify({"sucesso": False, "erro": "Token inválido ou expirado"}), 401)

    with get_connection() as connection:
        usuario = connection.execute(
            "SELECT id, nome, email, perfil FROM usuarios WHERE id = ?",
            (payload["sub"],),
        ).fetchone()

    if usuario is None:
        return None, (jsonify({"sucesso": False, "erro": "Usuário não encontrado"}), 401)
    return dict(usuario), None


def requer_login(funcao):
    @wraps(funcao)
    def protegida(*args, **kwargs):
        usuario, erro = extrair_usuario()
        if erro:
            return erro
        return funcao(usuario, *args, **kwargs)
    return protegida


def requer_admin(funcao):
    @wraps(funcao)
    def protegida(*args, **kwargs):
        usuario, erro = extrair_usuario()
        if erro:
            return erro
        if usuario["perfil"] != "administrador":
            return jsonify({"sucesso": False, "erro": "Acesso permitido apenas para administradores"}), 403
        return funcao(usuario, *args, **kwargs)
    return protegida


@auth_bp.post("/cadastro")
def cadastro():
    dados = request.get_json(silent=True) or {}
    nome = str(dados.get("nome", "")).strip()
    email = str(dados.get("email", "")).strip().lower()
    senha = str(dados.get("senha", ""))
    perfil = dados.get("perfil", "usuario")

    if not nome or not email or not senha:
        return jsonify({"sucesso": False, "erro": "nome, email e senha são obrigatórios"}), 400
    if perfil not in ("usuario", "administrador"):
        return jsonify({"sucesso": False, "erro": "perfil deve ser usuario ou administrador"}), 400

    with get_connection() as connection:
        existente = connection.execute("SELECT id FROM usuarios WHERE email = ?", (email,)).fetchone()
        if existente:
            return jsonify({"sucesso": False, "erro": "Email já cadastrado"}), 409

        cursor = connection.execute(
            "INSERT INTO usuarios (nome, email, senha, perfil) VALUES (?, ?, ?, ?)",
            (nome, email, generate_password_hash(senha), perfil),
        )
        usuario_id = cursor.lastrowid

    return jsonify({"sucesso": True, "dados": {"id": usuario_id, "nome": nome, "email": email, "perfil": perfil}}), 201


@auth_bp.post("/login")
def login():
    dados = request.get_json(silent=True) or {}
    email = str(dados.get("email", "")).strip().lower()
    senha = str(dados.get("senha", ""))

    if not email or not senha:
        return jsonify({"sucesso": False, "erro": "email e senha são obrigatórios"}), 400

    with get_connection() as connection:
        usuario = connection.execute(
            "SELECT * FROM usuarios WHERE email = ?", (email,)
        ).fetchone()

    if usuario is None or not check_password_hash(usuario["senha"], senha):
        return jsonify({"sucesso": False, "erro": "Credenciais inválidas"}), 401

    return jsonify({"sucesso": True, "dados": {"token": gerar_token(usuario)}})


@auth_bp.get("/perfil")
@requer_login
def perfil(usuario):
    return jsonify({"sucesso": True, "dados": usuario})
