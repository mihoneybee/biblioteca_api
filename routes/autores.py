# Desenvolvido por: Mel Isis Costa Silva
from flask import Blueprint, jsonify, request

from database import get_connection
from routes.auth import requer_admin

autores_bp = Blueprint("autores", __name__, url_prefix="/autores")


@autores_bp.get("")
def listar_autores():
    with get_connection() as connection:
        autores = connection.execute("SELECT * FROM autores ORDER BY id").fetchall()
    return jsonify({"sucesso": True, "dados": [dict(autor) for autor in autores]})


@autores_bp.get("/<int:autor_id>")
def consultar_autor(autor_id):
    with get_connection() as connection:
        autor = connection.execute("SELECT * FROM autores WHERE id = ?", (autor_id,)).fetchone()
    if autor is None:
        return jsonify({"sucesso": False, "erro": "Autor não encontrado"}), 404
    return jsonify({"sucesso": True, "dados": dict(autor)})


@autores_bp.post("")
@requer_admin
def criar_autor(usuario):
    dados = request.get_json(silent=True) or {}
    nome = str(dados.get("nome", "")).strip()
    if not nome:
        return jsonify({"sucesso": False, "erro": "O campo nome é obrigatório"}), 400

    with get_connection() as connection:
        cursor = connection.execute(
            "INSERT INTO autores (nome, nacionalidade) VALUES (?, ?)",
            (nome, dados.get("nacionalidade")),
        )
        autor_id = cursor.lastrowid

    return jsonify({"sucesso": True, "dados": {"id": autor_id, "nome": nome, "nacionalidade": dados.get("nacionalidade")}}), 201


@autores_bp.put("/<int:autor_id>")
@requer_admin
def atualizar_autor(usuario, autor_id):
    dados = request.get_json(silent=True) or {}
    nome = str(dados.get("nome", "")).strip()
    if not nome:
        return jsonify({"sucesso": False, "erro": "O campo nome é obrigatório"}), 400

    with get_connection() as connection:
        autor = connection.execute("SELECT id FROM autores WHERE id = ?", (autor_id,)).fetchone()
        if autor is None:
            return jsonify({"sucesso": False, "erro": "Autor não encontrado"}), 404
        connection.execute(
            "UPDATE autores SET nome = ?, nacionalidade = ? WHERE id = ?",
            (nome, dados.get("nacionalidade"), autor_id),
        )

    return jsonify({"sucesso": True, "dados": {"id": autor_id, "nome": nome, "nacionalidade": dados.get("nacionalidade")}})


@autores_bp.delete("/<int:autor_id>")
@requer_admin
def excluir_autor(usuario, autor_id):
    with get_connection() as connection:
        autor = connection.execute("SELECT id FROM autores WHERE id = ?", (autor_id,)).fetchone()
        if autor is None:
            return jsonify({"sucesso": False, "erro": "Autor não encontrado"}), 404
        try:
            connection.execute("DELETE FROM autores WHERE id = ?", (autor_id,))
        except Exception:
            return jsonify({"sucesso": False, "erro": "Autor possui livros cadastrados"}), 409

    return jsonify({"sucesso": True, "dados": {"mensagem": "Autor excluído com sucesso"}})
