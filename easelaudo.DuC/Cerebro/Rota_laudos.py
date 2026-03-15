"""
Rota_laudos.py — Rotas de laudos: próximo número e busca por número/OS
"""
from datetime import datetime
from flask import request, jsonify
from Configuracoes import ROOT_DIR, MEM_HISTORICO_PATH
from Busca_laudos import get_maior_laudo, find_arquivo_por_numero
from Helpers import read_json
import re, zipfile

def registrar(app):
    @app.route("/api/laudo/proximo")
    def api_proximo():
        maior = get_maior_laudo()
        return jsonify({"proximo": maior + 1, "ano": datetime.now().year})

    @app.route("/api/buscar", methods=["POST"])
    def api_buscar():
        q = str(request.json.get("q","")).strip()
        if not q:
            return jsonify({"found": False})

        hist = read_json(MEM_HISTORICO_PATH, {"laudos": []})
        laudos = hist.get("laudos", [])

        # Determina se é número de laudo ou OS
        if "/" in q:
            partes = q.split("/")
            numero = partes[0].strip()
        elif q.isdigit() and len(q) <= 4:
            # Pode ser OS ou laudo — tenta OS primeiro
            os_match = [l for l in laudos if str(l.get("ordem_servico","")) == q]
            if os_match:
                return jsonify({"found": True, "dados": os_match[-1]})
            numero = q
        else:
            numero = q

        # Busca por número de laudo
        num_match = [l for l in laudos if str(l.get("laudo_num","")) == numero]
        if num_match:
            return jsonify({"found": True, "dados": num_match[-1]})

        return jsonify({"found": False})
