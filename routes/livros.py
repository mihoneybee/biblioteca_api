# Desenvolvido por: Mel Isis Costa Silva
from flask import Blueprint, jsonify, request

from database import get_connection
from routes.auth import requer_admin

livros_bp = Blueprint("livros", __name__, url_prefix="/livros")


LIVRO_JOIN = """
    SELECT livros.id, livros.titulo, livros.ano,
           autores.id AS autor_id, autores.nome AS autor_nome,
           autores.nacionalidade AS autor_nacionalidade
    FROM livros
    JOIN autores ON autores.id = livros.autor_id
"""


@livros_bp.get("")
def listar_livros():
    with get_connection() as connection:
        livros = connection.execute(LIVRO_JOIN + " ORDER BY livros.id").fetchall()
    return jsonify({"sucesso": True, "dados": [dict(livro) for livro in livros]})


@livros_bp.get("/<int:livro_id>")
def consultar_livro(livro_id):
    with get_connection() as connection:
        livro = connection.execute(LIVRO_JOIN + " WHERE livros.id = ?", (livro_id,)).fetchone()
    if livro is None:
        return jsonify({"sucesso": False, "erro": "Livro não encontrado"}), 404
    return jsonify({"sucesso": True, "dados": dict(livro)})


@livros_bp.post("")
@requer_admin
def criar_livro(usuario):
    dados = request.get_json(silent=True) or {}
    titulo = str(dados.get("titulo", "")).strip()
    autor_id = dados.get("autor_id")

    if not titulo or autor_id is None:
        return jsonify({"sucesso": False, "erro": "titulo e autor_id são obrigatórios"}), 400

    with get_connection() as connection:
        autor = connection.execute("SELECT id FROM autores WHERE id = ?", (autor_id,)).fetchone()
        if autor is None:
            return jsonify({"sucesso": False, "erro": "Autor não encontrado"}), 404

        duplicado = connection.execute(
            "SELECT id FROM livros WHERE titulo = ? AND autor_id = ?",
            (titulo, autor_id),
        ).fetchone()
        if duplicado:
            return jsonify({"sucesso": False, "erro": "Este livro já está cadastrado para este autor"}), 409

        cursor = connection.execute(
            "INSERT INTO livros (titulo, ano, autor_id) VALUES (?, ?, ?)",
            (titulo, dados.get("ano"), autor_id),
        )
        livro_id = cursor.lastrowid

    return jsonify({"sucesso": True, "dados": {"id": livro_id, "titulo": titulo, "ano": dados.get("ano"), "autor_id": autor_id}}), 201


@livros_bp.put("/<int:livro_id>")
@requer_admin
def atualizar_livro(usuario, livro_id):
    dados = request.get_json(silent=True) or {}
    titulo = str(dados.get("titulo", "")).strip()
    autor_id = dados.get("autor_id")

    if not titulo or autor_id is None:
        return jsonify({"sucesso": False, "erro": "titulo e autor_id são obrigatórios"}), 400

    with get_connection() as connection:
        livro = connection.execute("SELECT id FROM livros WHERE id = ?", (livro_id,)).fetchone()
        if livro is None:
            return jsonify({"sucesso": False, "erro": "Livro não encontrado"}), 404
        autor = connection.execute("SELECT id FROM autores WHERE id = ?", (autor_id,)).fetchone()
        if autor is None:
            return jsonify({"sucesso": False, "erro": "Autor não encontrado"}), 404
        connection.execute(
            "UPDATE livros SET titulo = ?, ano = ?, autor_id = ? WHERE id = ?",
            (titulo, dados.get("ano"), autor_id, livro_id),
        )

    return jsonify({"sucesso": True, "dados": {"id": livro_id, "titulo": titulo, "ano": dados.get("ano"), "autor_id": autor_id}})


@livros_bp.delete("/<int:livro_id>")
@requer_admin
def excluir_livro(usuario, livro_id):
    with get_connection() as connection:
        livro = connection.execute("SELECT id FROM livros WHERE id = ?", (livro_id,)).fetchone()
        if livro is None:
            return jsonify({"sucesso": False, "erro": "Livro não encontrado"}), 404
        connection.execute("DELETE FROM livros WHERE id = ?", (livro_id,))

    return jsonify({"sucesso": True, "dados": {"mensagem": "Livro excluído com sucesso"}})
