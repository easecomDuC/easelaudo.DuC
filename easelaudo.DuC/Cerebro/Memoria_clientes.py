"""
Memoria_clientes.py — Salva e busca clientes na memória
"""
from Helpers import read_json, write_json
from Configuracoes import MEM_CLIENTES_PATH

def upsert_cliente(nome, cnpj):
    data = read_json(MEM_CLIENTES_PATH, {"clientes": []})
    clientes = data.get("clientes", [])
    for c in clientes:
        if c.get("nome") == nome or c.get("cnpj") == cnpj:
            c["nome"] = nome
            c["cnpj"] = cnpj
            write_json(MEM_CLIENTES_PATH, {"clientes": clientes})
            return
    clientes.append({"nome": nome, "cnpj": cnpj})
    write_json(MEM_CLIENTES_PATH, {"clientes": clientes})
