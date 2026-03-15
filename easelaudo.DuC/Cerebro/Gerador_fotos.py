"""
Gerador_fotos.py — Insere fotos no documento Word com layout automático
"""
import base64

PW, GAP, VGAP, PH = 5_759_450, 200_000, 200_000, 5_200_000

def fit(r, mw, mh):
    w = mw; h = int(w / r)
    if h > mh: h = mh; w = int(h * r)
    return w, h

def png_ratio(b):
    if len(b) > 24 and b[1:4] == b'PNG':
        wp = int.from_bytes(b[16:20], 'big')
        hp = int.from_bytes(b[20:24], 'big')
        return wp / hp if hp else 1.33
    return 1.33

def calcular_posicoes(img_bytes_list):
    ratios = [png_ratio(b) for b in img_bytes_list]
    n = len(img_bytes_list)
    pos = []
    if n == 1:
        w, h = fit(ratios[0], PW, int(PH * .85))
        pos.append((w, h, (PW - w) // 2, 0))
    elif n == 2:
        rH = int(PH * .85); mW = (PW - GAP) // 2
        a, b = fit(ratios[0], mW, rH), fit(ratios[1], mW, rH)
        aH = max(a[1], b[1]); x0 = (PW - a[0] - GAP - b[0]) // 2
        pos.append((a[0], a[1], x0, (aH - a[1]) // 2))
        pos.append((b[0], b[1], x0 + a[0] + GAP, (aH - b[1]) // 2))
    elif n == 3:
        rH = (PH - VGAP) // 2; mW = (PW - GAP) // 2
        t0, t1 = fit(ratios[0], mW, rH), fit(ratios[1], mW, rH)
        tH = max(t0[1], t1[1]); xT = (PW - t0[0] - GAP - t1[0]) // 2
        pos.append((t0[0], t0[1], xT, (tH - t0[1]) // 2))
        pos.append((t1[0], t1[1], xT + t0[0] + GAP, (tH - t1[1]) // 2))
        b0 = fit(ratios[2], PW, rH)
        pos.append((b0[0], b0[1], (PW - b0[0]) // 2, tH + VGAP))
    else:
        rH = (PH - VGAP) // 2; mW = (PW - GAP) // 2
        t0, t1 = fit(ratios[0], mW, rH), fit(ratios[1], mW, rH)
        tH = max(t0[1], t1[1]); xT = (PW - t0[0] - GAP - t1[0]) // 2
        pos.append((t0[0], t0[1], xT, (tH - t0[1]) // 2))
        pos.append((t1[0], t1[1], xT + t0[0] + GAP, (tH - t1[1]) // 2))
        b0, b1 = fit(ratios[2], mW, rH), fit(ratios[3], mW, rH)
        bH = max(b0[1], b1[1]); xB = (PW - b0[0] - GAP - b1[0]) // 2
        pos.append((b0[0], b0[1], xB, tH + VGAP + (bH - b0[1]) // 2))
        pos.append((b1[0], b1[1], xB + b0[0] + GAP, tH + VGAP + (bH - b1[1]) // 2))
    return pos

def gerar_xml_fotos(img_bytes_list, pos):
    NS_WP  = 'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"'
    NS_A   = 'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"'
    NS_PIC = 'xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"'
    NS_R   = 'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'
    rels_new, draws = [], []

    for i, bts in enumerate(img_bytes_list[:len(pos)]):
        rId = f"rImgEase{i+1}"; fn = f"imgEase{i+1}.png"
        w, h, x, y = pos[i]
        rels_new.append(
            f'<Relationship Id="{rId}" '
            f'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" '
            f'Target="media/{fn}"/>'
        )
        draws.append(
            f'<w:drawing><wp:anchor {NS_WP} behindDoc="0" distT="0" distB="0" '
            f'distL="114935" distR="114935" simplePos="0" locked="0" '
            f'layoutInCell="1" allowOverlap="1" relativeHeight="{7+i}">'
            f'<wp:simplePos x="0" y="0"/>'
            f'<wp:positionH relativeFrom="column"><wp:posOffset>{x}</wp:posOffset></wp:positionH>'
            f'<wp:positionV relativeFrom="paragraph"><wp:posOffset>{y}</wp:posOffset></wp:positionV>'
            f'<wp:extent cx="{w}" cy="{h}"/>'
            f'<wp:effectExtent l="0" t="0" r="0" b="0"/>'
            f'<wp:wrapNone/><wp:docPr id="{i+10}" name="Foto{i+1}"/>'
            f'<wp:cNvGraphicFramePr>'
            f'<a:graphicFrameLocks {NS_A} noChangeAspect="1"/>'
            f'</wp:cNvGraphicFramePr>'
            f'<a:graphic {NS_A}>'
            f'<a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            f'<pic:pic {NS_PIC}>'
            f'<pic:nvPicPr>'
            f'<pic:cNvPr id="{i+10}" name="Foto{i+1}"/>'
            f'<pic:cNvPicPr><a:picLocks noChangeAspect="1"/></pic:cNvPicPr>'
            f'</pic:nvPicPr>'
            f'<pic:blipFill>'
            f'<a:blip r:embed="{rId}" {NS_R}/>'
            f'<a:stretch><a:fillRect/></a:stretch>'
            f'</pic:blipFill>'
            f'<pic:spPr>'
            f'<a:xfrm><a:off x="0" y="0"/><a:ext cx="{w}" cy="{h}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'
            f'</pic:spPr>'
            f'</pic:pic></a:graphicData></a:graphic></wp:anchor></w:drawing>'
        )

    max_b = max(p[1] + p[3] for p in pos)
    brs   = "<w:br/>" * max(5, max_b // 228_600 + 3)
    rpr   = '<w:rPr><w:color w:val="000000"/><w:sz w:val="20"/><w:szCs w:val="20"/></w:rPr>'
    new_p = (
        f'<w:p><w:pPr><w:pStyle w:val="Textocentralizadoinferior"/>'
        f'<w:spacing w:before="0" w:after="0"/><w:jc w:val="left"/>{rpr}</w:pPr>'
        f'<w:r>{rpr}{brs}{"".join(draws)}</w:r></w:p>'
    )
    return new_p, rels_new
