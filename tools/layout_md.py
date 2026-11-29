#!/usr/bin/env python3
"""Cria o layout (fase M5) do Mega Drive MD-2 sem save a partir do esquematico.

Uso (python do sistema, com pcbnew): /usr/bin/python3 tools/layout_md.py
Le a netlist de megadrive/hardware-v1.0/foxcart.kicad_sch (kicad-cli), recria megadrive/hardware-v1.0/foxcart.kicad_pcb
com os footprints de _lib/foxcarts.pretty, posicoes, contorno, zonas de GND e keepouts. Nao roteia (ver route_md.py).
Dedo do conector PROVISORIO (D35); contorno 83 x 64 mm, dedos de 12,5 mm e 2 furos de fixacao (medidas do usuario, medidas.md).
"""
import os, re, subprocess, sys, tempfile
import xml.etree.ElementTree as ET
import pcbnew

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
HW = os.path.join(ROOT, "megadrive", "hardware-v1.0")
PCB = os.path.join(HW, "foxcart.kicad_pcb")
SCH = os.path.join(HW, "foxcart.kicad_sch")
PRETTY = os.path.join(ROOT, "_lib", "foxcarts.pretty")
mm = pcbnew.FromMM

X0, Y0, W, H = 100.0, 50.0, 83.0, 64.0      # contorno (medida do usuario 2026-11-23: 83 x 49 mm + 15 mm de folga = 64 mm max, dedos incluidos)
X1, Y1 = X0 + W, Y0 + H
FINGER_LEN = 6.858                            # comprimento do dedo (dado online, D43; o usuario mediu 12,5 mm e pediu os dados online)
FINGER_TOP = Y1 - FINGER_LEN                  # topo dos dedos
HOLE_D, HOLE_DX, HOLE_DY = 6.75, 6.5, 33.0    # furos de fixacao: D 6,75 e distancia 70 mm (smdCart, dado online preferido pelo usuario); 33 mm acima da borda dos dedos (usuario)
HOLES = [(X0 + HOLE_DX, Y1 - HOLE_DY), (X1 - HOLE_DX, Y1 - HOLE_DY)]
PLACE = {  # ref: (x, y, rot)
    "J1": (X0 + W / 2, FINGER_TOP, 0),
    "U1": (122.8, 58.0, 0), "U3": (122.8, 85.4, 0), "U2": (151.0, 58.0, 0), "U4": (151.0, 85.4, 0),
    "U5": (163.0, 56.0, 0),
    "C1": (135.5, 62.0, 90), "C2": (135.5, 70.0, 90), "C3": (135.5, 89.0, 90), "C4": (135.5, 97.0, 90),
    "C5": (167.0, 84.0, 90), "JP1": (166.0, 99.0, 0),
}
SILK = [("foxcarts MD-2 v1.0  2026-11-23", 141.5, 73.6, 0, "B", 1.0),
        ("github.com/legendaryredfox/foxcarts", 141.5, 75.0, 0, "B", 0.8),
        ("Hardware CC BY-NC-SA 4.0 | Software PolyForm Noncommercial 1.0.0", 141.5, 76.3, 0, "B", 0.8),
        ("Medidas: Open-ED (MIT), smdCart (MPL-2.0), MD-Flash-Cart-4MB (CERN OHL v1.2)", 141.5, 77.6, 0, "B", 0.8),
        ("A1-A32: face F.Cu", 113.0, 104.2, 0, "F", 0.8), ("B1-B32: face B.Cu", 113.0, 104.2, 0, "B", 0.8),
        ("JP1: FECHAR UM LADO", 166.0, 94.4, 0, "F", 0.8), ("1-2 /UWR, 3-2 /LWR", 166.0, 95.6, 0, "F", 0.8)]


def netlist():
    tmp = os.path.join(tempfile.mkdtemp(), "md.net")
    subprocess.run(["kicad-cli", "sch", "export", "netlist", "--format", "kicadxml", "--output", tmp, SCH], check=True, capture_output=True)
    root = ET.parse(tmp).getroot()
    comps = {c.get("ref"): (c.findtext("value"), c.findtext("footprint")) for c in root.iter("comp")}
    nets = {}
    for n in root.iter("net"):
        name = n.get("name", "")
        nodes = [(x.get("ref"), x.get("pin")) for x in n.iter("node")]
        nets[name] = nodes
    return comps, nets


def seg(b, x1, y1, x2, y2, layer="Edge.Cuts", w=0.1):
    s = pcbnew.PCB_SHAPE(b)
    s.SetShape(pcbnew.SHAPE_T_SEGMENT)
    s.SetStart(pcbnew.VECTOR2I(mm(x1), mm(y1))); s.SetEnd(pcbnew.VECTOR2I(mm(x2), mm(y2)))
    s.SetLayer(b.GetLayerID(layer)); s.SetWidth(mm(w)); b.Add(s)


def text(b, s_, x, y, rot, side, size):
    t = pcbnew.PCB_TEXT(b)
    t.SetText(s_); t.SetPosition(pcbnew.VECTOR2I(mm(x), mm(y)))
    t.SetLayer(pcbnew.F_SilkS if side == "F" else pcbnew.B_SilkS)
    t.SetTextSize(pcbnew.VECTOR2I(mm(size), mm(size))); t.SetTextThickness(mm(0.15 if size >= 0.8 else 0.12))
    t.SetTextAngleDegrees(rot)
    if side == "B": t.SetMirrored(True)
    b.Add(t)


def rule_area(b, name, layers, pts, no_tracks, no_vias, no_fill):
    for layer in layers:
        z = pcbnew.ZONE(b)
        z.SetIsRuleArea(True); z.SetZoneName(f"{name}_{layer}")
        z.SetDoNotAllowTracks(no_tracks); z.SetDoNotAllowVias(no_vias); z.SetDoNotAllowZoneFills(no_fill)
        z.SetDoNotAllowPads(False); z.SetDoNotAllowFootprints(False)
        z.SetLayer(layer)
        o = z.Outline(); o.NewOutline()
        for x, y in pts: o.Append(mm(x), mm(y))
        b.Add(z)


def main():
    comps, nets = netlist()
    b = pcbnew.LoadBoard(PCB)
    for f in list(b.GetFootprints()): b.RemoveNative(f)
    for t in list(b.GetTracks()): b.RemoveNative(t)
    for z in list(b.Zones()): b.RemoveNative(z)
    for d in list(b.GetDrawings()): b.RemoveNative(d)
    b.GetDesignSettings().SetBoardThickness(mm(1.6))
    # nets
    ni = {}
    for name in nets:
        if name.startswith("unconnected"): continue
        n = pcbnew.NETINFO_ITEM(b, name); b.Add(n); ni[name] = n
    pin_net = {}
    for name, nodes in nets.items():
        if name.startswith("unconnected"): continue
        for ref, pin in nodes: pin_net[(ref, pin)] = ni[name]
    # footprints
    for ref, (value, fpid) in sorted(comps.items()):
        lib, name = fpid.split(":")
        fp = pcbnew.FootprintLoad(PRETTY, name)
        fp.SetReference(ref); fp.SetValue(value)
        x, y, rot = PLACE[ref]
        fp.SetPosition(pcbnew.VECTOR2I(mm(x), mm(y)))
        if rot: fp.SetOrientationDegrees(rot)
        for pad in fp.Pads():
            n = pin_net.get((ref, pad.GetNumber()))
            if n is not None: pad.SetNet(n)
        b.Add(fp)
    for k, (hx, hy) in enumerate(HOLES, 1):
        fp = pcbnew.FOOTPRINT(b); fp.SetReference(f"H{k}"); fp.SetValue("Furo de fixacao")
        fp.SetPosition(pcbnew.VECTOR2I(mm(hx), mm(hy)))
        fp.SetAttributes(pcbnew.FP_EXCLUDE_FROM_BOM | pcbnew.FP_EXCLUDE_FROM_POS_FILES | pcbnew.FP_BOARD_ONLY)
        pad = pcbnew.PAD(fp); pad.SetAttribute(pcbnew.PAD_ATTRIB_NPTH); pad.SetShape(pcbnew.PAD_SHAPE_CIRCLE)
        pad.SetSize(pcbnew.VECTOR2I(mm(HOLE_D), mm(HOLE_D))); pad.SetDrillSize(pcbnew.VECTOR2I(mm(HOLE_D), mm(HOLE_D)))
        pad.SetLayerSet(pcbnew.LSET.AllCuMask()); pad.SetPosition(pcbnew.VECTOR2I(mm(hx), mm(hy)))
        fp.Add(pad); b.Add(fp)
    # contorno (retangulo; cantos e entalhes da carcaca PENDENTES)
    for a, c in (((X0, Y0), (X1, Y0)), ((X1, Y0), (X1, Y1)), ((X1, Y1), (X0, Y1)), ((X0, Y1), (X0, Y0))):
        seg(b, a[0], a[1], c[0], c[1], "Edge.Cuts", 0.1)
    # sem cobre nem trilha sob a aba de contatos, exceto stubs (feitos depois); sem preenchimento de zona na aba
    rule_area(b, "janela_dedos", (pcbnew.F_Cu, pcbnew.B_Cu), [(X0, FINGER_TOP - 0.9), (X1, FINGER_TOP - 0.9), (X1, Y1), (X0, Y1)], False, True, True)
    # zonas de GND nas duas faces, 0,5 mm da borda
    gnd = ni["/GND"] if "/GND" in ni else ni["GND"]
    for layer in (pcbnew.F_Cu, pcbnew.B_Cu):
        z = pcbnew.ZONE(b)
        z.SetLayer(layer); z.SetNet(gnd)
        z.SetPadConnection(pcbnew.ZONE_CONNECTION_THERMAL)
        z.SetMinThickness(mm(0.25)); z.SetLocalClearance(mm(0.3))
        z.SetThermalReliefGap(mm(0.3)); z.SetThermalReliefSpokeWidth(mm(0.4))
        z.SetMinIslandArea(int(10e12)); z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS)
        o = z.Outline(); o.NewOutline()
        for xx, yy in ((X0 + 0.5, Y0 + 0.5), (X1 - 0.5, Y0 + 0.5), (X1 - 0.5, Y1 - 0.5), (X0 + 0.5, Y1 - 0.5)): o.Append(mm(xx), mm(yy))
        b.Add(z)
    for s_ in SILK: text(b, *s_)
    b.Save(PCB)
    print("ok", PCB, len(comps), "componentes,", len(ni), "redes")


if __name__ == "__main__":
    main()
