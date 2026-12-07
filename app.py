# Desenvolvido por: Mel Isis Costa Silva
import os

from flask import Flask, jsonify

from database import init_db
from routes.autores import autores_bp
from routes.livros import livros_bp
from routes.auth import auth_bp

app = Flask(__name__)
app.config["JWT_SECRET"] = os.getenv("JWT_SECRET", "biblioteca-api-secret-teste")

app.register_blueprint(autores_bp)
app.register_blueprint(livros_bp)
app.register_blueprint(auth_bp)


@app.get("/")
def index():
    return jsonify({"sucesso": True, "dados": {"mensagem": "Biblioteca API ativa"}})


@app.errorhandler(404)
def not_found(error):
    return jsonify({"sucesso": False, "erro": "Recurso não encontrado"}), 404


@app.errorhandler(405)
def method_not_allowed(error):
    return jsonify({"sucesso": False, "erro": "Método não permitido"}), 405


@app.errorhandler(500)
def internal_error(error):
    return jsonify({"sucesso": False, "erro": "Erro interno do servidor"}), 500


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
