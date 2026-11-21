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

import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from boards import CFG, PCB, ROOT, FLASH_FP, single_pad_nets  # noqa: E402
mm = pcbnew.FromMM
V = lambda x, y: pcbnew.VECTOR2I(mm(x), mm(y))

UP = CFG["up"]  # deslocamento dos componentes (exceto J1) para cima: canal de roteamento entre eles e os fingers (D25)
OUTLINE = CFG["outline"]
DY = CFG["dy"]
PLACE = CFG["place"]

DESCRIPTION = "Silicon Storage Technology (SSF) 512k x 8 Flash ROM"
DATASHEET = "http://ww1.microchip.com/downloads/en/DeviceDoc/25022B.pdf"  # igual ao do simbolo SST39SF040

def swap_flash(b):
    """D33: troca a flash U1 (DIP-32) pelo soquete PLCC-32 THT. Os numeros dos pinos sao os mesmos; copia redes, caminho do simbolo e campos."""
    old = {f.GetReference(): f for f in b.GetFootprints()}["U1"]
    if str(old.GetFPID().GetLibItemName()) == FLASH_FP:
        old.GetField("Datasheet").SetText(DATASHEET); old.GetField("Description").SetText(DESCRIPTION)
        return
    new = pcbnew.FootprintLoad(os.path.join(ROOT, "_lib", "foxcarts.pretty"), FLASH_FP)
    new.SetFPID(pcbnew.LIB_ID("foxcarts", FLASH_FP))
    DS = old.GetFieldText("Datasheet")
    new.SetReference("U1"); new.SetValue(old.GetValue()); new.SetPath(old.GetPath())
    new.GetField("Datasheet").SetText(DS); new.GetField("Description").SetText(DESCRIPTION)
    new.SetPosition(old.GetPosition())
    nets = {pad.GetNumber(): pad.GetNet() for pad in old.Pads()}
    for pad in new.Pads():
        pad.SetNet(nets[pad.GetNumber()])
    b.RemoveNative(old)
    b.Add(new)
    print("U1 trocado por", FLASH_FP)

def main():
    b = pcbnew.LoadBoard(PCB)
    swap_flash(b)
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
    # espessura
    b.GetDesignSettings().SetBoardThickness(mm(CFG["thickness"]))
    # trilhas/vias antigas
    for t in list(b.GetTracks()):
        b.RemoveNative(t)
    # stub de saida de cada finger com rede (evita que o roteador faca fan-out com vias na aba)
    j1 = fps["J1"]
    lone = single_pad_nets(b)
    for pad in j1.Pads():
        net = pad.GetNet()
        if net is None or net.GetNetname() == "" or net.GetNetname().startswith("unconnected") or net.GetNetname() in lone:
            continue
        pos = pad.GetPosition()
        layer = pcbnew.F_Cu if pad.IsOnLayer(pcbnew.F_Cu) else pcbnew.B_Cu
        w = 0.6 if net.GetNetname() in ("/+5V", "/GND") else 0.2
        t = pcbnew.PCB_TRACK(b)
        t.SetStart(pcbnew.VECTOR2I(pos.x, mm(129.5 + DY))); t.SetEnd(pcbnew.VECTOR2I(pos.x, mm(125.5 + DY)))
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
    kx0, kx1 = CFG["keepout_x"]; ky = CFG["keepout_ymax"]
    keepout("janela_dedos_B", pcbnew.B_Cu, [(kx0, CFG["keepout_b"]), (kx1, CFG["keepout_b"]), (kx1, ky), (kx0, ky)])
    keepout("janela_dedos_F", pcbnew.F_Cu, [(kx0, CFG["keepout_f"]), (kx1, CFG["keepout_f"]), (kx1, ky), (kx0, ky)])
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
