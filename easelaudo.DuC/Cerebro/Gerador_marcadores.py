"""
Gerador_marcadores.py — Substitui marcadores no XML do Word
"""
import re

def ex(s):
    return str(s).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")

def substituir_marcadores(doc_xml, dados, ano):
    subs_texto = [
        ("*(LN)/*(a)",             f"{dados.get('laudo_num','')}/{ano[-2:]}"),
        ("*(D)/*(M)/*(A)",         f"{dados.get('dia','')}/{dados.get('mes','')}/{ano}"),
        ("*(OS)",                  dados.get("ordem_servico","")),
        ("*(CLIENTE)",             dados.get("cliente_nome","")),
        ("*(CNPJ)",                dados.get("cliente_cnpj","")),
        ("*(TECNICO)",             dados.get("tecnico","")),
        ("*(TRABALHO REALIZADO)",  dados.get("trabalho","")),
        ("*(NS)",                  dados.get("num_serie","")),
        ("*(FRQ)",                 dados.get("frequencia","")),
        ("*(DEFEITO APRESENTADO)", dados.get("defeito","")),
        ("*(PERICIA REALIZADA)",   dados.get("pericia","")),
        ("*(CONCLUSÃO)",           dados.get("conclusao","")),
    ]

    def proc(m):
        p = m.group(0)
        texto = "".join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>', p))
        for marcador, valor in subs_texto:
            if marcador in texto:
                ppr   = re.search(r'<w:pPr>.*?</w:pPr>', p, re.DOTALL)
                ppr_s = ppr.group(0) if ppr else ""
                pr    = re.search(r'<w:r[ >].*?</w:r>', p, re.DOTALL)
                rpr   = re.search(r'<w:rPr>.*?</w:rPr>', pr.group(0), re.DOTALL) if pr else None
                rpr_s = rpr.group(0) if rpr else ""
                prefixo = texto.split("*")[0]
                novo_txt = ex(prefixo + valor)
                run = f'<w:r>{rpr_s}<w:t xml:space="preserve">{novo_txt}</w:t></w:r>'
                tag = re.match(r'<w:p[^>]*>', p).group(0)
                return tag + ppr_s + run + "</w:p>"
        return p

    return re.sub(r'<w:p[ >].*?</w:p>', proc, doc_xml, flags=re.DOTALL)
