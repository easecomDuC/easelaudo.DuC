"""
Rota_defeitos.py — Rotas de defeitos: GET e POST
"""
from flask import request, jsonify
from Configuracoes import MEM_DEFEITOS_PATH
from Helpers import read_json, write_json

def registrar(app):
    @app.route("/api/defeitos", methods=["GET"])
    def api_get_defeitos():
        return jsonify(read_json(MEM_DEFEITOS_PATH, {"defeitos": []}))

    @app.route("/api/defeitos", methods=["POST"])
    def api_save_defeitos():
        write_json(MEM_DEFEITOS_PATH, request.json)
        return jsonify({"ok": True})
