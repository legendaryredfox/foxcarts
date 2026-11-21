#!/bin/sh
# Reconstroi o layout de uma placa (famicom|nes) a partir do roteamento ja feito na placa temporaria (<placa>/hardware-v1.0/.route_tmp/).
# Uso: sh tools/build_board.sh famicom|nes
# Roteamento novo (so se mudar a posicao dos componentes): BOARD=<placa> route_nes.py prep -> Freerouting -> import_ses no MCP.
set -e
cd "$(dirname "$0")/.."
export BOARD=${1:?uso: build_board.sh famicom|nes}
PY=/usr/bin/python3
PCB=$BOARD/hardware-v1.0/foxcart.kicad_pcb
$PY tools/layout_nes.py        # contorno, posicoes, keepouts, zonas
$PY tools/route_nes.py merge   # trilhas/vias do Freerouting + stubs dos fingers
$PY tools/finish_nes.py        # zonas, GND dos fingers, vias de costura, serigrafia
if [ "$BOARD" = nes ]; then
  $PY tools/route_astar.py $PCB /GND 82.125 126.2 F C3 2 0.3
fi
kicad-cli pcb drc --refill-zones --save-board --schematic-parity --format report -o /tmp/${BOARD}_drc.rpt $PCB | tail -3
