#!/usr/bin/env python3
"""Posiciona o layout do NES (fase 9): contorno, componentes, keepout dos fingers e zonas de GND.

Rodar com o python do sistema (precisa do modulo pcbnew do KiCad):
    /usr/bin/python3 tools/layout_nes.py
Le e grava nes/hardware-v1.0/foxcart.kicad_pcb (criado por create_board_from_schematic).
Depois: roteamento (Freerouting), `kicad-cli pcb drc --refill-zones --save-board`.
Contorno: nes/docs/contorno.md (D25). Convencao: origem do footprint DIP = pino 1; rotacao 90 deixa os pinos ao longo de +x e a outra fileira 7,62 / 15,24 mm acima.
"""
import os
import pcbnew

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PCB = os.path.join(ROOT, "nes", "hardware-v1.0", "foxcart.kicad_pcb")
mm = pcbnew.FromMM
V = lambda x, y: pcbnew.VECTOR2I(mm(x), mm(y))

UP = 6.0  # deslocamento dos componentes (exceto J1) para cima: canal de roteamento entre eles e os fingers (D25)
OUTLINE = [(77, 69.4 - UP), (177, 69.4 - UP), (177, 99), (172, 99), (172, 101.5), (175.5, 101.5), (175.5, 107.5), (177, 107.5),
           (177, 127), (173.75, 127), (173.75, 141.5), (80.25, 141.5), (80.25, 127), (77, 127), (77, 110), (78.5, 110),
           (78.5, 104), (82, 104), (82, 101.5), (77, 101.5)]

# ref: (x, y, rotacao)
PLACE = {
    "J1": (127, 127, 0),
    "U1": (84, 119.5, 90), "U2": (128.5, 119.5, 90),
    "U3": (82, 92, 90), "U4": (109, 92, 90), "U5": (131.5, 92, 90), "U6": (151, 92, 90),
    "U7": (82, 80, 90), "U8": (112, 80, 90),
    "JP1": (138, 76, 0), "JP2": (150, 76, 0),
    "C1": (98, 96.4, 0), "C2": (143, 96.4, 0), "C3": (85, 96.4, 0), "C4": (115, 96.4, 0),
    "C5": (135, 96.4, 0), "C6": (158, 96.4, 0), "C7": (103, 76, 0), "C8": (124, 76, 0),
}

def main():
    b = pcbnew.LoadBoard(PCB)
    # contorno
    for d in list(b.GetDrawings()):
        if d.GetLayer() == pcbnew.Edge_Cuts:
            b.RemoveNative(d)
    n = len(OUTLINE)
    for i in range(n):
        s = pcbnew.PCB_SHAPE(b)
        s.SetShape(pcbnew.SHAPE_T_SEGMENT)
        s.SetLayer(pcbnew.Edge_Cuts)
        s.SetStart(V(*OUTLINE[i])); s.SetEnd(V(*OUTLINE[(i + 1) % n]))
        s.SetWidth(mm(0.1))
        b.Add(s)
    # componentes
    fps = {f.GetReference(): f for f in b.GetFootprints()}
    for ref, (x, y, r) in PLACE.items():
        fp = fps[ref]
        fp.SetPosition(V(x, y - (0 if ref == 'J1' else UP))); fp.SetOrientationDegrees(r)
    # espessura 1,2 mm
    b.GetDesignSettings().SetBoardThickness(mm(1.2))
    # trilhas/vias antigas
    for t in list(b.GetTracks()):
        b.RemoveNative(t)
    # stub de saida de cada finger com rede (evita que o roteador faca fan-out com vias na aba)
    j1 = fps["J1"]
    for pad in j1.Pads():
        net = pad.GetNet()
        if net is None or net.GetNetname() == "" or net.GetNetname().startswith("unconnected"):
            continue
        pos = pad.GetPosition()
        layer = pcbnew.F_Cu if pad.IsOnLayer(pcbnew.F_Cu) else pcbnew.B_Cu
        w = 0.6 if net.GetNetname() in ("/+5V", "/GND") else 0.2
        t = pcbnew.PCB_TRACK(b)
        t.SetStart(pcbnew.VECTOR2I(pos.x, mm(129.5))); t.SetEnd(pcbnew.VECTOR2I(pos.x, mm(125.5)))
        t.SetWidth(mm(w)); t.SetLayer(layer); t.SetNet(net)
        b.Add(t)
        if net.GetNetname() == "/GND":
            pad.SetLocalZoneConnection(pcbnew.ZONE_CONNECTION_FULL)
    # remove zonas antigas e keepouts
    for z in list(b.Zones()):
        b.RemoveNative(z)
    def keepout(name, layer, pts, tracks=True, vias=True, pour=True):
        z = pcbnew.ZONE(b)
        z.SetIsRuleArea(True); z.SetZoneName(name)
        z.SetDoNotAllowTracks(tracks); z.SetDoNotAllowVias(vias); z.SetDoNotAllowZoneFills(pour)
        z.SetDoNotAllowPads(False); z.SetDoNotAllowFootprints(False)
        z.SetLayer(layer)
        o = z.Outline(); o.NewOutline()
        for x, y in pts: o.Append(mm(x), mm(y))
        b.Add(z)
    # fingers: nada de trilha/via/cobre alheio onde a mascara esta aberta (B: y>=130,5; F: y>=135). Margem de 1 mm para dentro do pad
    keepout("janela_dedos_B", pcbnew.B_Cu, [(77, 130), (177, 130), (177, 142), (77, 142)])
    keepout("janela_dedos_F", pcbnew.F_Cu, [(77, 134.5), (177, 134.5), (177, 142), (77, 142)])
    # zonas de GND nas duas faces
    gnd = b.FindNet("/GND")
    for layer in (pcbnew.F_Cu, pcbnew.B_Cu):
        z = pcbnew.ZONE(b)
        z.SetLayer(layer); z.SetNet(gnd)
        z.SetMinThickness(mm(0.25)); z.SetLocalClearance(mm(0.3))
        z.SetPadConnection(pcbnew.ZONE_CONNECTION_THERMAL)
        z.SetThermalReliefGap(mm(0.3)); z.SetThermalReliefSpokeWidth(mm(0.4))
        z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS)
        o = z.Outline(); o.NewOutline()
        for x, y in OUTLINE: o.Append(mm(x), mm(y))
        b.Add(z)
    b.Save(PCB)
    print("ok", PCB)

if __name__ == "__main__":
    main()
