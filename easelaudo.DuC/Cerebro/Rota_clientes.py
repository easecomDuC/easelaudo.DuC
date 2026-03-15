"""
Rota_clientes.py — Rotas de clientes: GET e POST
"""
from flask import request, jsonify
from Configuracoes import MEM_CLIENTES_PATH
from Helpers import read_json, write_json

def registrar(app):
    @app.route("/api/clientes", methods=["GET"])
    def api_get_clientes():
        return jsonify(read_json(MEM_CLIENTES_PATH, {"clientes": []}))

    @app.route("/api/clientes", methods=["POST"])
    def api_save_clientes():
        write_json(MEM_CLIENTES_PATH, request.json)
        return jsonify({"ok": True})
