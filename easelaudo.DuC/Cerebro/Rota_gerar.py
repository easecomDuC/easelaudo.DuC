"""
Rota_gerar.py — Rota /api/gerar: gera o laudo Word e salva nos locais corretos
"""
import re, urllib.parse
from datetime import datetime
from flask import request, jsonify
from Configuracoes import ROOT_DIR, get_template_path
from Gerador_documento import gerar_docx_bytes
from Busca_laudos import get_maior_laudo, find_arquivo_por_numero, find_arquivo_em_pasta2
from Memoria_historico import salvar_historico
from Memoria_clientes import upsert_cliente

def registrar(app):
    @app.route("/api/gerar", methods=["POST"])
    def api_gerar():
        body    = request.json
        dados   = body.get("dados", {})
        imagens = body.get("imagens", [])

        tp = get_template_path()
        if not tp.exists():
            return jsonify({"error": "Documento_parametrizado.doc não encontrado: " + str(tp)}), 400

        try:
            laudo_num     = int(dados.get("laudo_num", 0))
            maior         = get_maior_laudo()
            ano           = str(dados.get("ano", datetime.now().year))
            cliente       = str(dados.get("cliente_nome","sem_cliente"))
            ordem         = str(dados.get("ordem_servico",""))
            eh_novo       = laudo_num > maior
            cliente_limpo = re.sub(r'[<>:"/\\|?*]', '_', cliente).strip()
            fname         = f"{ano}_{laudo_num}_Laudo Técnico OS{ordem}.doc"

            docx_bytes = gerar_docx_bytes(dados, imagens)

            # Local 1: pasta raiz
            local1 = ROOT_DIR / fname
            if eh_novo:
                ant = find_arquivo_por_numero(laudo_num)
                if ant and ant.exists(): ant.unlink()
            with open(local1, "wb") as f:
                f.write(docx_bytes)

            # Local 2: LAUDOS {ano}\{cliente}\
            pasta2 = ROOT_DIR / f"LAUDOS {ano}" / cliente_limpo
            pasta2.mkdir(parents=True, exist_ok=True)
            local2 = pasta2 / fname
            if not eh_novo:
                ant2 = find_arquivo_em_pasta2(laudo_num, ano, cliente_limpo)
                if ant2 and ant2.exists(): ant2.unlink()
            with open(local2, "wb") as f:
                f.write(docx_bytes)

            salvar_historico(dados, fname)
            upsert_cliente(cliente, str(dados.get("cliente_cnpj","")))

            assunto = urllib.parse.quote("Laudo pronto")
            corpo   = urllib.parse.quote(f"{cliente}\n{fname}")
            mailto  = (f"mailto:assistencia@easecom.tec.br"
                       f"?cc=operacional@easecom.tec.br"
                       f"&subject={assunto}&body={corpo}")

            return jsonify({
                "ok":      True,
                "arquivo": fname,
                "local1":  str(local1),
                "local2":  str(local2),
                "eh_novo": eh_novo,
                "mailto":  mailto,
            })

        except Exception as e:
            import traceback
            return jsonify({"error": str(e), "trace": traceback.format_exc()}), 500
