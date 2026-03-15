"""
Memoria_historico.py — Salva histórico de laudos gerados
"""
from datetime import datetime
from Helpers import read_json, write_json
from Configuracoes import MEM_HISTORICO_PATH

def salvar_historico(dados, fname):
    hist = read_json(MEM_HISTORICO_PATH, {"laudos": []})
    laudos = hist.get("laudos", [])
    laudos = [l for l in laudos if l.get("laudo_num") != dados.get("laudo_num")]
    laudos.append({**dados, "arquivo": fname, "gerado_em": datetime.now().isoformat()})
    write_json(MEM_HISTORICO_PATH, {"laudos": laudos})
