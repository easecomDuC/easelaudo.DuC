"""
Gerador_documento.py — Monta o documento Word final com marcadores e fotos
"""
import base64, zipfile, io
from datetime import datetime
from Configuracoes import get_template_path
from Gerador_marcadores import substituir_marcadores
from Gerador_fotos import calcular_posicoes, gerar_xml_fotos

def gerar_docx_bytes(dados, imagens_b64):
    tp = get_template_path()
    with open(tp, "rb") as f:
        raw = f.read()

    zin      = zipfile.ZipFile(io.BytesIO(raw), "r")
    doc_xml  = zin.read("word/document.xml").decode("utf-8")
    rels_xml = zin.read("word/_rels/document.xml.rels").decode("utf-8")
    ct_xml   = zin.read("[Content_Types].xml").decode("utf-8")

    ano = str(dados.get("ano", datetime.now().year))

    # Substitui marcadores
    doc_xml = substituir_marcadores(doc_xml, dados, ano)

    # Processa fotos
    img_bytes_list = [base64.b64decode(b64) for b64 in imagens_b64]
    pos = []

    idx_i = doc_xml.find('*(FOTOS INICIO)')
    idx_f = doc_xml.find('*(FOTOS ', idx_i + 20) if idx_i != -1 else -1

    if img_bytes_list and idx_i != -1 and idx_f != -1:
        p_start  = doc_xml.rfind('<w:p>', 0, idx_i)
        p_end    = doc_xml.find('</w:p>', idx_f) + 6
        pos      = calcular_posicoes(img_bytes_list)
        new_p, rels_new = gerar_xml_fotos(img_bytes_list, pos)
        doc_xml  = doc_xml[:p_start] + new_p + doc_xml[p_end:]
        rels_xml = rels_xml.replace("</Relationships>", "\n".join(rels_new) + "\n</Relationships>")
        if 'Extension="png"' not in ct_xml:
            ct_xml = ct_xml.replace("</Types>", '<Default Extension="png" ContentType="image/png"/>\n</Types>')

    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            if item.filename == "word/document.xml":
                zout.writestr(item, doc_xml.encode("utf-8"))
            elif item.filename == "word/_rels/document.xml.rels":
                zout.writestr(item, rels_xml.encode("utf-8"))
            elif item.filename == "[Content_Types].xml":
                zout.writestr(item, ct_xml.encode("utf-8"))
            else:
                zout.writestr(item, zin.read(item.filename))
        for i, bts in enumerate(img_bytes_list[:len(pos)]):
            zout.writestr(f"word/media/imgEase{i+1}.png", bts)
    zin.close()
    return out.getvalue()
