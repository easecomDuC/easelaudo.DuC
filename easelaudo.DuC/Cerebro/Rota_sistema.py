"""
Rota_sistema.py — Rota /api/sistema: retorna hostname e root_dir
"""
from flask import jsonify
from Configuracoes import HOSTNAME, ROOT_DIR

def registrar(app):
    @app.route("/api/sistema")
    def api_sistema():
        return jsonify({"hostname": HOSTNAME, "root_dir": str(ROOT_DIR)})
