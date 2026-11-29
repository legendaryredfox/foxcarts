#!/bin/zsh
# Depois do Freerouting do MD: importa .ses, copia para a placa real, limpa vias de 1 camada, GND solido nos pads, costura.
cd "$(dirname "$0")/.."
ROUTE_TMP=$PWD/megadrive/hardware-v1.0/.route_tmp BOARD=md /usr/bin/python3 tools/ses_import.py 2>&1 | grep importadas
/usr/bin/python3 tools/route_md.py merge 2>&1 | grep copiadas
/usr/bin/python3 - <<'PY' 2>&1 | grep -v "FakeAssoc\|Debug\|assert"
import pcbnew
P="megadrive/hardware-v1.0/foxcart.kicad_pcb"
b=pcbnew.LoadBoard(P)
for f in b.GetFootprints():
    for p in f.Pads():
        if p.GetNetname()=="/GND" and p.GetDrillSize().x>0 and f.GetReference()!="J1":
            p.SetLocalZoneConnection(pcbnew.ZONE_CONNECTION_FULL)
tr=[t for t in b.GetTracks() if t.Type()==pcbnew.PCB_TRACE_T]
rem=0
for v in [t for t in b.GetTracks() if t.Type()==pcbnew.PCB_VIA_T]:
    pos=v.GetPosition(); layers=set()
    for t in tr:
        if t.GetNetCode()==v.GetNetCode() and (t.GetStart()==pos or t.GetEnd()==pos): layers.add(t.GetLayer())
    pads=[p for f in b.GetFootprints() for p in f.Pads() if p.GetPosition()==pos]
    if len(layers)==1 and not pads and v.GetNetname()!="/GND": b.RemoveNative(v); rem+=1
print("vias removidas",rem)
b.Save(P)
PY
/usr/bin/python3 tools/stitch_md.py 2>&1 | grep -v "FakeAssoc\|Debug\|assert"
