"""
Configuracoes.py — Caminhos e variáveis globais
"""
import socket
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent
SITE_DIR = BASE_DIR / "Site"
ROOT_DIR = BASE_DIR.parent

def get_template_path():
    p = BASE_DIR / "Documento_parametrizado" / "Documento_parametrizado.doc"
    if p.exists(): return p
    p = BASE_DIR / "Documento_parametrizado" / "Documento_parametrizado.docx"
    if p.exists(): return p
    return BASE_DIR / "Documento_parametrizado" / "Documento_parametrizado.doc"

MEM_DIR            = BASE_DIR / "Memoria"
MEM_TECNICOS_PATH  = MEM_DIR / "Memoria_dos_tecnicos.json"
MEM_DEFEITOS_PATH  = MEM_DIR / "Memoria_dos_defeitos.json"
MEM_HISTORICO_PATH = MEM_DIR / "Memoria_dos_laudos.json"
MEM_CLIENTES_PATH  = MEM_DIR / "Memoria_dos_clientes.json"

HOSTNAME = socket.gethostname()
