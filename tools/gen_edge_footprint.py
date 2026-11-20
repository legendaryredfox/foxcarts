#!/usr/bin/env python3
"""Gera _lib/foxcarts.pretty/Famicom_Edge_60.kicad_mod.

Medidas (largura/comprimento/posição dos 60 contatos, janela de máscara) recriadas a partir de
Gumball2415/NES-Famicom-Cartridge-Dimensions, placa HVC-CNROM-256K-01 (TAPR OHL v1.0,
Copyright 2007 TAPR, http://www.tapr.org/OHL), medida em cartucho real (+-0,05 mm).
Origem do footprint: centro da aba dos contatos, y=0 no início da aba; borda de inserção em y=10,7.
"""
import os, sys

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_lib", "foxcarts.pretty", "Famicom_Edge_60.kicad_mod")

# (x, y_centro, largura, comprimento, camada) por pino, conforme o footprint medido
def pads():
    out = []
    for n in range(1, 31):
        x = -37.33 + 2.54 * (n - 1) if n not in (1, 30) else (-37.33 if n == 1 else 37.33)
        if n == 1:   out.append((n, -37.33, 6.35, 2.6, 6.7, "F.Cu"))
        elif n == 30: out.append((n, 37.33, 6.35, 2.6, 6.7, "F.Cu"))
        elif n == 16: out.append((n, 1.27, 6.35, 1.6, 6.7, "F.Cu"))
        else:        out.append((n, -34.29 + 2.54 * (n - 2), 5.85, 1.6, 5.7, "F.Cu"))
    for n in range(31, 61):
        k = n - 31
        if n == 31:  out.append((n, -37.33, 6.35, 2.6, 6.7, "B.Cu"))
        else:        out.append((n, -34.29 + 2.54 * (n - 32), 5.85, 1.6, 5.7, "B.Cu"))
    return out

def main():
    L = []
    a = L.append
    a('(footprint "Famicom_Edge_60"')
    a('\t(version 20260206)')
    a('\t(generator "gen_edge_footprint.py")')
    a('\t(layer "F.Cu")')
    a('\t(descr "Contatos de borda Famicom, 60 pinos (30 por face), passo 2,54 mm, fingers 1,6 x 5,7 mm. Medidas: Gumball2415/NES-Famicom-Cartridge-Dimensions (TAPR OHL v1.0).")')
    a('\t(tags "Famicom edge connector 60 pin")')
    a('\t(property "Reference" "J**" (at 0 -2 0) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))')
    a('\t(property "Value" "Famicom_Edge_60" (at 0 12.5 0) (layer "F.Fab") (effects (font (size 1 1) (thickness 0.15))))')
    a('\t(attr exclude_from_bom)')
    for n, x, y, w, h, layer in pads():
        a(f'\t(pad "{n}" connect rect (at {x:.2f} {y:.2f}) (size {w} {h}) (layers "{layer}"))')
    # janela de máscara (sem solda sobre os fingers), as duas faces
    for ly in ("F.Mask", "B.Mask"):
        a(f'\t(fp_poly (pts (xy 39.2 10.7) (xy -39.2 10.7) (xy -39.2 4) (xy 39.2 4)) (stroke (width 0.1) (type solid)) (fill yes) (layer "{ly}"))')
    # contorno da aba e da borda de inserção (guia)
    for x1, y1, x2, y2 in [(-39.2, 0, 39.2, 0), (-39.2, 0, -39.2, 10.7), (39.2, 0, 39.2, 10.7), (-39.2, 10.7, 39.2, 10.7)]:
        a(f'\t(fp_line (start {x1} {y1}) (end {x2} {y2}) (stroke (width 0.1) (type default)) (layer "Dwgs.User"))')
    a(f'\t(fp_text user "borda de inserção: chanfro" (at 0 9.7 0) (layer "Dwgs.User") (effects (font (size 0.8 0.8) (thickness 0.1))))')
    a(')')
    open(OUT, "w").write("\n".join(L) + "\n")
    print("ok", OUT, len(pads()), "pads")

if __name__ == "__main__":
    main()
