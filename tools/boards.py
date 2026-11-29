"""Configuracao por placa para layout.py / route_nes.py / finish_nes.py (Famicom e NES).
Selecao: variavel de ambiente BOARD (famicom|nes; padrao nes)."""
import os

BOARD = os.environ.get("BOARD", "nes")
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PCB = os.path.join(ROOT, BOARD, "hardware-v1.0", "foxcart.kicad_pcb")
FLASH_FP = "PLCC-32_THT-Socket"  # D33: flash em PLCC-32 com soquete THT (mesmos numeros de pino do DIP-32)

UP_NES = 6.0
CFG = {
    "nes": dict(
        thickness=1.2,
        dy=0.0,  # deslocamento dos stubs dos fingers em relacao ao NES (topo dos pads em y=128,5)
        up=UP_NES,
        outline=[(77, 69.4 - UP_NES), (177, 69.4 - UP_NES), (177, 99), (172, 99), (172, 101.5), (175.5, 101.5), (175.5, 107.5),
                 (177, 107.5), (177, 127), (173.75, 127), (173.75, 141.5), (80.25, 141.5), (80.25, 127), (77, 127), (77, 110),
                 (78.5, 110), (78.5, 104), (82, 104), (82, 101.5), (77, 101.5)],
        place={
            "J1": (127, 127, 0),
            "U1": (96, 107.5, 0), "U2": (128.5, 119.5, 90),
            "U3": (82, 92, 90), "U4": (109, 92, 90), "U5": (131.5, 92, 90), "U6": (151, 92, 90),
            "U7": (82, 80, 90), "U8": (112, 80, 90),
            "JP1": (138, 76, 0), "JP2": (150, 76, 0),
            "C1": (98, 96.4, 0), "C2": (143, 96.4, 0), "C3": (85, 96.4, 0), "C4": (115, 96.4, 0),
            "C5": (135, 96.4, 0), "C6": (158, 96.4, 0), "C7": (103, 76, 0), "C8": (124, 76, 0)},
        keepout_b=130.0, keepout_f=134.5, keepout_x=(77, 177), keepout_ymax=142,
        strip_x=(70, 184), strip_ymax=143,
        solid=[("U3", "10"), ("U8", "4"), ("C4", "2"), ("U1", "16"), ("U7", "8"), ("C1", "2"), ("U4", "13"), ("C5", "2")],
        gnd_link=("82.125", "125.0", "F", "C3", "2"), gnd_vy=125.0,
        silk=[("foxcarts NES v1.1  2026-11-21", 128, 64.9, 0, "F", 0.8), ("github.com/legendaryredfox/foxcarts", 128, 66.5, 0, "F", 0.8),
              ("Hardware CC BY-NC-SA 4.0 | Software PolyForm Noncommercial 1.0.0", 132, 73.0, 0, "F", 0.8),
              ("Base: OSCR | medidas: NES-EWROM-01 (TAPR OHL)", 132, 74.5, 0, "F", 0.8), ("CIC: so U7 OU U8", 157, 69.0, 0, "F", 0.8),
              ("ETIQUETA 1-36", 79.8, 124.0, 90, "F", 0.8), ("TRASEIRO 37-72", 79.8, 112.0, 90, "B", 0.8)],
        ref_j1=(127, 128.2),
    ),
    "famicom": dict(
        thickness=1.2,
        dy=1.5,  # topo dos pads dos fingers em y=130,0 (aba de 10,7 mm; footprint Famicom_Edge_60)
        up=0.0,
        outline=[(82.0, 80.9), (172.0, 80.9), (172.0, 101.8), (161.0, 101.8), (161.0, 103.8), (172.0, 103.8), (172.0, 127.0),
                 (166.2, 127.0), (166.2, 137.7), (87.8, 137.7), (87.8, 127.0), (82.0, 127.0), (82.0, 103.8), (93.0, 103.8),
                 (93.0, 101.8), (82.0, 101.8)],
        place={
            "J1": (127, 127, 0),
            "U1": (104, 108, 0), "U2": (135, 122, 90),
            "U3": (86.5, 93, 90), "U4": (112.9, 93, 90), "U5": (134.2, 93, 90), "U6": (152.9, 93, 90),
            "JP1": (108, 98.5, 0), "JP2": (115, 98.5, 0),
            "C1": (90.0, 112.0, 90), "C2": (139.5, 102.6, 0), "C3": (99, 97.8, 0), "C4": (123, 97.8, 0),
            "C5": (143, 97.8, 0), "C6": (161, 97.8, 0)},
        keepout_b=131.5, keepout_f=131.5, keepout_x=(82, 172), keepout_ymax=138,
        strip_x=(80, 174), strip_ymax=139,
        solid=[("U1", "16"), ("U2", "14")], gnd_link=None, gnd_dx=1.0, ref_above=["C2"],
        silk=[("foxcarts Famicom v1.1  2026-11-21", 84.5, 82.5, 0, "F", 0.9), ("github.com/legendaryredfox/foxcarts", 126.0, 82.5, 0, "F", 0.9),
              ("ETIQUETA 1-30", 85.2, 125.5, 90, "F", 0.9),
              ("Hardware CC BY-NC-SA 4.0 | Software PolyForm Noncommercial 1.0.0", 169.5, 82.0, 0, "B", 0.8),
              ("Base: OSCR | medidas: NES-Famicom-Cartridge-Dimensions (TAPR OHL) | ref.: famicart (MIT)", 169.5, 83.6, 0, "B", 0.8),
              ("TRASEIRO 31-60", 85.2, 110.0, 90, "B", 0.9)],
        ref_j1=(127, 130.0 - 1.0),
    ),
    "md": {},  # Mega Drive: layout_md.py/route_md.py tem a propria configuracao; aqui so para o ses_import.py importar
}[BOARD]

def single_pad_nets(b):
    """Redes que so tem o pad do finger (nada para ligar): nao recebem stub nem ponto de saida."""
    cnt = {}
    for fp in b.GetFootprints():
        for pad in fp.Pads():
            n = pad.GetNetname()
            cnt[n] = cnt.get(n, 0) + 1
    return {n for n, c in cnt.items() if c < 2}
