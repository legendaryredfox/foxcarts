#!/bin/sh
# Reconstroi o layout do NES a partir do roteamento ja feito na placa temporaria (nes/hardware-v1.0/.route_tmp/).
# Passos de roteamento novo (so se mudar a posicao dos componentes): ver tools/route_nes.py (prep -> Freerouting -> import_ses no MCP).
set -e
cd "$(dirname "$0")/.."
PY=/usr/bin/python3
PCB=nes/hardware-v1.0/foxcart.kicad_pcb
$PY tools/layout_nes.py        # contorno, posicoes, keepouts, zonas
$PY tools/route_nes.py merge   # trilhas/vias do Freerouting + stubs dos fingers
$PY tools/finish_nes.py        # zonas, GND dos fingers, vias de costura, serigrafia
# liga o GND dos fingers ao resto (o A* acha o caminho pelo canal)
$PY tools/route_astar.py $PCB /GND 82.125 126.2 F C3 2 0.3
kicad-cli pcb drc --refill-zones --save-board --format report -o /tmp/nes_drc.rpt $PCB | tail -3
