"""
Busca_laudos.py — Funções para buscar laudos existentes por número ou OS
"""
import re
from Configuracoes import ROOT_DIR

def get_maior_laudo():
    maior = 0
    pattern = re.compile(r'^\d{4}_(\d+)_Laudo', re.IGNORECASE)
    for f in ROOT_DIR.iterdir():
        if f.suffix.lower() in ('.docx', '.doc'):
            m = pattern.match(f.name)
            if m: maior = max(maior, int(m.group(1)))
    for ano_dir in ROOT_DIR.iterdir():
        if ano_dir.is_dir() and ano_dir.name.startswith('LAUDOS'):
            for cliente_dir in ano_dir.iterdir():
                if cliente_dir.is_dir():
                    for f in cliente_dir.iterdir():
                        if f.suffix.lower() in ('.docx', '.doc'):
                            m = pattern.match(f.name)
                            if m: maior = max(maior, int(m.group(1)))
    return maior

def find_arquivo_por_numero(numero):
    pattern = re.compile(rf'^\d{{4}}_{numero}_Laudo', re.IGNORECASE)
    for f in ROOT_DIR.iterdir():
        if f.suffix.lower() in ('.docx', '.doc') and pattern.match(f.name):
            return f
    for ano_dir in ROOT_DIR.iterdir():
        if ano_dir.is_dir() and ano_dir.name.startswith('LAUDOS'):
            for cliente_dir in ano_dir.iterdir():
                if cliente_dir.is_dir():
                    for f in cliente_dir.iterdir():
                        if f.suffix.lower() in ('.docx', '.doc') and pattern.match(f.name):
                            return f
    return None

def find_arquivo_em_pasta2(numero, ano, cliente_limpo):
    pasta = ROOT_DIR / f"LAUDOS {str(ano)}" / cliente_limpo
    if not pasta.exists(): return None
    pattern = re.compile(rf'^\d{{4}}_{numero}_Laudo', re.IGNORECASE)
    for f in pasta.iterdir():
        if f.suffix.lower() in ('.docx', '.doc') and pattern.match(f.name):
            return f
    return None
