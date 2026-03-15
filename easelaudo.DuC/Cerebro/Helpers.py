"""
Helpers.py — Funções auxiliares: leitura/escrita JSON
"""
import json
from Configuracoes import MEM_DIR

def read_json(path, default):
    try:
        if path.exists():
            with open(path, encoding="utf-8") as f:
                return json.load(f)
    except Exception:
        pass
    return default

def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def init_memoria():
    from Configuracoes import MEM_TECNICOS_PATH, MEM_DEFEITOS_PATH, MEM_HISTORICO_PATH, MEM_CLIENTES_PATH
    MEM_DIR.mkdir(parents=True, exist_ok=True)
    for path, default in [
        (MEM_TECNICOS_PATH,  {"tecnicos": []}),
        (MEM_DEFEITOS_PATH,  {"defeitos": []}),
        (MEM_HISTORICO_PATH, {"laudos":   []}),
        (MEM_CLIENTES_PATH,  {"clientes": []}),
    ]:
        if not path.exists():
            write_json(path, default)
