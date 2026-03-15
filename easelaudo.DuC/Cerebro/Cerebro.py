"""
Cerebro.py — Servidor principal Flask
Importa e registra todas as rotas dos módulos separados
"""
import sys, os, threading, webbrowser
sys.path.insert(0, os.path.dirname(__file__))

from flask import Flask, send_from_directory
from Configuracoes import SITE_DIR, BASE_DIR
from Helpers import init_memoria
import Rota_sistema, Rota_template, Rota_tecnicos
import Rota_clientes, Rota_defeitos, Rota_laudos, Rota_gerar

app = Flask(__name__, static_folder=str(SITE_DIR), static_url_path="")

# Registra todas as rotas
Rota_sistema.registrar(app)
Rota_template.registrar(app)
Rota_tecnicos.registrar(app)
Rota_clientes.registrar(app)
Rota_defeitos.registrar(app)
Rota_laudos.registrar(app)
Rota_gerar.registrar(app)

@app.route("/")
def index():
    return send_from_directory(str(SITE_DIR), "Pagina_principal.html")

def open_browser():
    import time; time.sleep(1.2)
    webbrowser.open("http://127.0.0.1:5000")

if __name__ == "__main__":
    init_memoria()
    threading.Thread(target=open_browser, daemon=True).start()
    app.run(host="127.0.0.1", port=5000, debug=False, use_reloader=False)
