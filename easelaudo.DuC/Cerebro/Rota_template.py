"""
Rota_template.py — Rotas do template: status e upload
"""
import base64
from flask import request, jsonify
from Configuracoes import get_template_path

def registrar(app):
    @app.route("/api/template/status")
    def api_template_status():
        tp = get_template_path()
        return jsonify({"exists": tp.exists(), "path": str(tp)})

    @app.route("/api/template/upload", methods=["POST"])
    def api_template_upload():
        tp  = get_template_path()
        raw = base64.b64decode(request.json.get("data",""))
        with open(tp, "wb") as f:
            f.write(raw)
        return jsonify({"ok": True})
