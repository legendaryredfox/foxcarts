#!/usr/bin/env python3
"""Roteamento do Mega Drive MD-2 em duas etapas (mesma ideia do route_nes.py, D27).

    /usr/bin/python3 tools/route_md.py prep     # placa temporaria sem J1, com pontos de teste no lugar dos dedos, e route_tmp.dsn
    java -jar ~/.kicad-mcp/freerouting.jar -de route_tmp.dsn -do route_tmp.ses -mp 20   (em .route_tmp/)
    ROUTE_TMP=<.route_tmp> BOARD=md /usr/bin/python3 tools/ses_import.py
    /usr/bin/python3 tools/route_md.py merge    # copia trilhas e vias para a placa real e liga cada dedo ao seu ponto

Os pads de GND dos CIs e capacitores vao ao roteador (arvore de GND, 2026-11-23: ilhas isoladas); o resto fica para as zonas. Os dedos A (F.Cu) e B (B.Cu) tem o mesmo x: os pontos de teste ficam a
+-0,625 mm do x do dedo (A a +, B a -).
"""
import os, shutil, sys
import pcbnew

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
HW = os.path.join(ROOT, "megadrive", "hardware-v1.0")
PCB = os.path.join(HW, "foxcart.kicad_pcb")
TMP = os.environ.get("ROUTE_TMP", os.path.join(HW, ".route_tmp"))
TPCB, DSN, SES = (os.path.join(TMP, n) for n in ("route_tmp.kicad_pcb", "route_tmp.dsn", "route_tmp.ses"))
mm = pcbnew.FromMM
Y1 = 114.0
FINGER_TOP = Y1 - 6.858
TP_Y = FINGER_TOP - 2.0      # y dos pontos de saida (acima do topo dos dedos)
STRIP_Y = FINGER_TOP - 1.4   # faixa de stubs: sem trilha/via do roteador abaixo disto


def fingers(b):
    j1 = {f.GetReference(): f for f in b.GetFootprints()}["J1"]
    out = []
    for pad in j1.Pads():
        net = pad.GetNetname()
        if not net or net.startswith("unconnected"): continue
        front = pad.IsOnLayer(pcbnew.F_Cu)
        out.append((pad.GetNumber(), net, pad.GetPosition().x, front))
    return j1, out


GND_SKIP = set()
GND_TP = {"A18"}   # dedo de GND no meio da faixa: preso entre stubs de sinal, entra no roteador como os demais


def prep():
    os.makedirs(TMP, exist_ok=True)
    shutil.copy(PCB, TPCB)
    b = pcbnew.LoadBoard(TPCB)
    j1, fing = fingers(b)
    b.RemoveNative(j1)
    for t in list(b.GetTracks()): b.RemoveNative(t)
    for z in list(b.Zones()):
        if not z.GetIsRuleArea(): b.RemoveNative(z)
    for fp in b.GetFootprints():  # pads cujo vizinho de sinal fica preso pela arvore de GND: ficam para a zona e vias de costura
        for pad in fp.Pads():
            if pad.GetNetname() == "/GND" and (fp.GetReference(), pad.GetNumber()) in GND_SKIP: pad.SetNetCode(0)
    # os pads de GND dos CIs e capacitores ficam no roteamento: o roteador faz a arvore de GND (ilhas fechadas por sinais nao
    # recebem a zona); as zonas de GND completam depois (stitch_md.py)
    for layer in (pcbnew.F_Cu, pcbnew.B_Cu):
        z = pcbnew.ZONE(b)
        z.SetIsRuleArea(True); z.SetZoneName("faixa_stubs")
        z.SetDoNotAllowTracks(True); z.SetDoNotAllowVias(True); z.SetDoNotAllowZoneFills(False)
        z.SetDoNotAllowPads(False); z.SetDoNotAllowFootprints(False); z.SetLayer(layer)
        o = z.Outline(); o.NewOutline()
        for x, y in ((99.0, STRIP_Y), (185.0, STRIP_Y), (185.0, Y1 + 1), (99.0, Y1 + 1)): o.Append(mm(x), mm(y))
        b.Add(z)
    n = 0
    for num, net, xpad, front in fing:
        if net == "/GND" and num not in GND_TP: continue
        x = xpad + mm(0.625 if front else -0.625)
        fp = pcbnew.FOOTPRINT(b)
        fp.SetReference("TP" + num); fp.SetPosition(pcbnew.VECTOR2I(x, mm(TP_Y)))
        pad = pcbnew.PAD(fp)
        pad.SetNumber("1"); pad.SetAttribute(pcbnew.PAD_ATTRIB_PTH); pad.SetShape(pcbnew.PAD_SHAPE_CIRCLE)
        pad.SetSize(pcbnew.VECTOR2I(mm(0.8), mm(0.8))); pad.SetDrillSize(pcbnew.VECTOR2I(mm(0.4), mm(0.4)))
        pad.SetLayerSet(pad.PTHMask()); pad.SetPosition(pcbnew.VECTOR2I(x, mm(TP_Y)))
        pad.SetNet(b.FindNet(net))
        fp.Add(pad); b.Add(fp); n += 1
    b.Save(TPCB)
    ok = pcbnew.ExportSpecctraDSN(b, DSN)
    t = open(DSN, encoding="utf-8").read()
    t = t.replace("(width 600)", "(width 300)")   # a classe Power (0,6 mm) trava o roteador; alargar depois onde couber
    open(DSN, "w", encoding="utf-8").write(t)
    print("pontos:", n, "DSN:", ok)


def merge():
    t = pcbnew.LoadBoard(TPCB)
    b = pcbnew.LoadBoard(PCB)
    for tr in list(b.GetTracks()): b.RemoveNative(tr)
    nt = nv = 0
    for tr in t.GetTracks():
        net = b.FindNet(tr.GetNetname())
        if tr.Type() == pcbnew.PCB_VIA_T:
            v = pcbnew.PCB_VIA(b)
            v.SetPosition(tr.GetPosition()); v.SetWidth(tr.GetWidth(pcbnew.F_Cu)); v.SetDrill(tr.GetDrillValue())
            v.SetViaType(tr.GetViaType()); v.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu); v.SetNet(net); b.Add(v); nv += 1
        elif tr.Type() == pcbnew.PCB_TRACE_T:
            n = pcbnew.PCB_TRACK(b)
            n.SetStart(tr.GetStart()); n.SetEnd(tr.GetEnd()); n.SetWidth(tr.GetWidth()); n.SetLayer(tr.GetLayer()); n.SetNet(net)
            b.Add(n); nt += 1
    j1, fing = fingers(b)
    for num, net, xpad, front in fing:
        layer = pcbnew.F_Cu if front else pcbnew.B_Cu
        netitem = b.FindNet(net)
        if net == "/GND" and num not in GND_TP:     # stub curto para dentro da zona de GND (preenchimento fica acima da faixa dos dedos)
            s_ = pcbnew.PCB_TRACK(b)
            s_.SetStart(pcbnew.VECTOR2I(xpad, mm(FINGER_TOP + 0.6))); s_.SetEnd(pcbnew.VECTOR2I(xpad, mm(FINGER_TOP - 1.2)))
            s_.SetWidth(mm(0.6)); s_.SetLayer(layer); s_.SetNet(netitem); b.Add(s_)
            continue
        px = xpad + mm(0.625 if front else -0.625)
        w = 0.6 if net == "/+5V" else 0.2
        for (x1, y1, x2, y2) in ((xpad, FINGER_TOP + 0.6, xpad, FINGER_TOP - 0.7), (xpad, FINGER_TOP - 0.7, None, TP_Y)):
            s_ = pcbnew.PCB_TRACK(b)
            s_.SetStart(pcbnew.VECTOR2I(xpad, mm(y1))); s_.SetEnd(pcbnew.VECTOR2I(xpad if x2 is not None else px, mm(y2)))
            s_.SetWidth(mm(w)); s_.SetLayer(layer); s_.SetNet(netitem); b.Add(s_)
        v = pcbnew.PCB_VIA(b)
        v.SetPosition(pcbnew.VECTOR2I(px, mm(TP_Y))); v.SetWidth(mm(0.6)); v.SetDrill(mm(0.3))
        v.SetViaType(pcbnew.VIATYPE_THROUGH); v.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu); v.SetNet(netitem); b.Add(v)
    b.Save(PCB)
    print("copiadas:", nt, "trilhas,", nv, "vias")


if __name__ == "__main__":
    {"prep": prep, "merge": merge}[sys.argv[1]]()
