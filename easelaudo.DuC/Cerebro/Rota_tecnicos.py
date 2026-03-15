"""
Rota_tecnicos.py — Rotas de técnicos: GET e POST
"""
from flask import request, jsonify
from Configuracoes import MEM_TECNICOS_PATH
from Helpers import read_json, write_json

def registrar(app):
    @app.route("/api/tecnicos", methods=["GET"])
    def api_get_tecnicos():
        return jsonify(read_json(MEM_TECNICOS_PATH, {"tecnicos": []}))

    @app.route("/api/tecnicos", methods=["POST"])
    def api_save_tecnicos():
        write_json(MEM_TECNICOS_PATH, request.json)
        return jsonify({"ok": True})
