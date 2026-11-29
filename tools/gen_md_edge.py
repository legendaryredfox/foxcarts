#!/usr/bin/env python3
"""Gera _lib/foxcarts.pretty/MD_Edge_64.kicad_mod (Mega Drive / Genesis, 64 contatos, 32 por face).

D43 (2026-11-23): dedo 1,905 x 6,858 mm (0,075 x 0,27 pol), o valor do GENESIS-EDGE (db-electronics) usado em Bobrowicz, soniccd123 (2 repos) e windsorschmidt/md-flashcart. Pesquisa em 19 repositorios do GitHub: largura 1,524 a 2,0 mm, comprimento 5,08 a 6,985 mm (ver docs/decisoes.md D43). O usuario mediu 12,5 mm, mas pediu os dados online. Nao confirmado em cartucho real. Tres fontes divergem: Open-ED (MIT)
2,0 x 6,5 mm; MD-Flash-Cart-4MB (CERN OHL v1.2) 1,52 x 6,0 mm; GENESIS-EDGE do db-electronics via soniccd123 (sem LICENSE, so a medida) 1,905 x 6,858 mm. Nao confirmado em cartucho real;
nao usar em fabricacao ate o usuario medir. So fatos e medidas, nada de layout copiado.
Passo 2,54 mm. Pino A1 em x = +39,37 (lado direito, visto de F.Cu), B1 na outra face no mesmo x
(convencao conferida na rede GND/VCC5 do Open-ED). Fingers A em F.Cu, B em B.Cu.
Origem: centro da aba; y=0 no inicio da aba, borda de insercao em y = 12,5.
"""
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_lib", "foxcarts.pretty", "MD_Edge_64.kicad_mod")
W, L, PITCH = 1.905, 6.858, 2.54


def x_of(n):
    return 2.54 * (16.5 - n)


def main():
    a = []
    a.append('(footprint "MD_Edge_64"')
    a.append('\t(version 20260206)')
    a.append('\t(generator "gen_md_edge.py")')
    a.append('\t(layer "F.Cu")')
    a.append('\t(descr "Contatos de borda Mega Drive/Genesis, 64 pinos (32 por face), passo 2,54 mm. dedo 1,905 x 6,858 mm (dado online, D43; faixa nas fontes: largura 1,524 a 2,0, comprimento 5,08 a 6,985). A1..A32 em F.Cu, B1..B32 em B.Cu.")')
    a.append('\t(tags "Mega Drive Genesis edge connector 64 pin")')
    a.append('\t(property "Reference" "J**" (at 0 -2 0) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))')
    a.append('\t(property "Value" "MD_Edge_64" (at 0 9.5 0) (layer "F.Fab") (effects (font (size 1 1) (thickness 0.15))))')
    a.append('\t(attr exclude_from_bom)')
    for n in range(1, 33):
        a.append(f'\t(pad "A{n}" connect rect (at {x_of(n):.2f} {L/2:.2f}) (size {W} {L}) (layers "F.Cu"))')
    for n in range(1, 33):
        a.append(f'\t(pad "B{n}" connect rect (at {x_of(n):.2f} {L/2:.2f}) (size {W} {L}) (layers "B.Cu"))')
    half = 2.54 * 16 + 0.1
    for ly in ("F.Mask", "B.Mask"):
        a.append(f'\t(fp_poly (pts (xy {half:.2f} {L} ) (xy {-half:.2f} {L}) (xy {-half:.2f} 0.5) (xy {half:.2f} 0.5)) (stroke (width 0.1) (type solid)) (fill yes) (layer "{ly}"))')
    w = 2.54 * 16 + 1.27
    for x1, y1, x2, y2 in [(-w, 0, w, 0), (-w, 0, -w, L), (w, 0, w, L), (-w, L, w, L)]:
        a.append(f'\t(fp_line (start {x1:.2f} {y1}) (end {x2:.2f} {y2}) (stroke (width 0.1) (type default)) (layer "Dwgs.User"))')
    a.append('\t(fp_text user "dedo 1,905 x 6,858 mm (D43); chanfro na borda de insercao" (at 0 8.0 0) (layer "Dwgs.User") (effects (font (size 0.8 0.8) (thickness 0.1))))')
    a.append(')')
    open(OUT, "w").write("\n".join(a) + "\n")
    print("ok", OUT, 64, "pads")


if __name__ == "__main__":
    main()
