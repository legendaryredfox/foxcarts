#!/usr/bin/env python3
"""Importa o .ses do Freerouting na placa temporaria sem o ImportSpecctraSES (que devolve False em alguns casos).
Le (net ...(wire (path <camada> <largura> x y ...)) (via <nome> x y)) em unidades de 0,1 um, y invertido.
Uso: BOARD=<placa> /usr/bin/python3 tools/ses_import.py   (usa <placa>/hardware-v1.0/.route_tmp/route_tmp.{kicad_pcb,ses})"""
import os, re, sys
import pcbnew
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from boards import ROOT, BOARD  # noqa: E402

TMP = os.environ.get("ROUTE_TMP", os.path.join(ROOT, BOARD, "hardware-v1.0", ".route_tmp"))
TPCB, SES = os.path.join(TMP, "route_tmp.kicad_pcb"), os.path.join(TMP, "route_tmp.ses")
U = 1e4  # unidades do .ses por mm (resolution um 10)
mm = pcbnew.FromMM

def main():
    b = pcbnew.LoadBoard(TPCB)
    for t in list(b.GetTracks()):
        b.RemoveNative(t)
    s = open(SES, encoding="utf-8").read()
    s = s[s.index("(network_out"):]
    # blocos "(net "nome" ... )" no nivel 3 de indentacao
    nt = nv = 0
    parts = re.split(r'\n      \(net "([^"]+)"', s)  # [antes, nome1, corpo1, nome2, corpo2, ...]
    for name, body in zip(parts[1::2], parts[2::2]):
        net = b.FindNet(name)
        if net is None:
            print("rede desconhecida:", name); continue
        for p in re.finditer(r'\(path (\S+) (\d+)\s+((?:-?\d+ -?\d+\s*)+)\)', body):
            layer = pcbnew.F_Cu if p.group(1) == "F.Cu" else pcbnew.B_Cu
            w = int(p.group(2)) / U
            pts = [tuple(map(int, l.split())) for l in p.group(3).strip().split("\n")]
            for a_, c_ in zip(pts, pts[1:]):
                if a_ == c_:
                    continue
                t = pcbnew.PCB_TRACK(b)
                t.SetStart(pcbnew.VECTOR2I(mm(a_[0] / U), mm(-a_[1] / U))); t.SetEnd(pcbnew.VECTOR2I(mm(c_[0] / U), mm(-c_[1] / U)))
                t.SetWidth(mm(w)); t.SetLayer(layer); t.SetNet(net); b.Add(t); nt += 1
        for v in re.finditer(r'\(via "([^"]+)" (-?\d+) (-?\d+)\s*\)', body):
            sz = re.search(r'_(\d+):(\d+)_um', v.group(1))
            via = pcbnew.PCB_VIA(b)
            via.SetPosition(pcbnew.VECTOR2I(mm(int(v.group(2)) / U), mm(-int(v.group(3)) / U)))
            via.SetWidth(mm(int(sz.group(1)) / 1000)); via.SetDrill(mm(int(sz.group(2)) / 1000))
            via.SetViaType(pcbnew.VIATYPE_THROUGH); via.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu); via.SetNet(net); b.Add(via); nv += 1
    b.Save(TPCB)
    print("importadas:", nt, "trilhas,", nv, "vias")

if __name__ == "__main__":
    main()
