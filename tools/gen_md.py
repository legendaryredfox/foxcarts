#!/usr/bin/env python3
"""Gera o esquematico do Mega Drive MD-2 sem save (fase M4) e o simbolo MD_Edge_64.

Saidas:
  _lib/foxcarts.kicad_sym                       (acrescenta/substitui o simbolo MD_Edge_64)
  megadrive/hardware-v1.0/foxcart.kicad_sch     (J1, U1-U5, C1-C5, JP1; so rotulos de rede, sem fios)

Fonte da verdade da pinagem: megadrive/docs/pinmap.md (coluna "Sinal (oscr_minimal)", 4 fontes concordam nos pinos).
Blocos e ligacoes: megadrive/docs/esquema.md (D34). Simbolos de flash, 74LS139, C e jumper vem do esquematico do Famicom.
Uso: python3 -I tools/gen_md.py
"""
import os, re, sys, uuid

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_nes as G  # pin_text, sym_block, extract_block, label, noconn

ROOT = os.path.join(HERE, "..")
LIB = os.path.join(ROOT, "_lib")
FAM_SCH = os.path.join(ROOT, "famicom", "hardware-v1.0", "foxcart.kicad_sch")
OUT_DIR = os.path.join(ROOT, "megadrive", "hardware-v1.0")
PINMAP = os.path.join(ROOT, "megadrive", "docs", "pinmap.md")
U = G.U
SHEET_UUID = "7d3b2f0e-5c1a-4e6b-9a40-2f8c1b6d3e51"

# ---------------------------------------------------------------- pinagem
USED_SIGNALS = {"GND", "VCC", "/CAS0", "/CE_0", "/LWR", "/UWR"} | {f"A{i}" for i in range(1, 22)} | {f"D{i}" for i in range(0, 16)}


def read_pinmap():
    pins = {}
    for line in open(PINMAP, encoding="utf-8"):
        m = re.match(r"\|\s*([AB]\d+)\s*\|\s*([^|]+?)\s*\|", line)
        if m and m.group(1) not in pins:
            pins[m.group(1)] = m.group(2)
    assert len(pins) == 64, len(pins)
    return pins


def net_of(pin, sig):
    """Nome da rede de um pino do conector, ou None se fica sem ligacao."""
    if pin == "B32":  # /CART ao GND (M5 do spec)
        return "GND"
    if sig not in USED_SIGNALS:
        return None
    return {"VCC": "+5V", "/CAS0": "nCAS0", "/CE_0": "nCE0", "/LWR": "nLWR", "/UWR": "nUWR"}.get(sig, sig)


def pin_name(sig):
    return ("~{" + sig[1:] + "}") if sig.startswith("/") else sig


# ---------------------------------------------------------------- simbolo do conector
def row_y(n):  # n = 1..32
    return round(39.37 - 2.54 * (n - 1), 2)


def edge_symbol(pins):
    P = []
    for side, x, ang in (("A", -10.16, 0), ("B", 10.16, 180)):
        for n in range(1, 33):
            key = f"{side}{n}"
            typ = "passive"
            if key in ("A1",): typ = "power_out"   # um so driver de GND
            if key in ("A2",): typ = "power_out"   # um so driver de +5V
            P.append(G.pin_text(typ, x, row_y(n), ang, pin_name(pins[key]), key))
    return G.sym_block("MD_Edge_64", "J", "MD_Edge_64", "foxcarts:MD_Edge_64",
                       "Contatos de borda Mega Drive/Genesis 64 pinos. Pinos A1-A32 a esquerda, B1-B32 a direita. Fonte: megadrive/docs/pinmap.md",
                       7.62, 41.91, P, "no")


def update_symlib(pins):
    p = os.path.join(LIB, "foxcarts.kicad_sym")
    s = open(p, encoding="utf-8").read()
    blk = edge_symbol(pins)
    m = re.search(r'\n\t\(symbol "MD_Edge_64"\n', s)
    if m:
        i = m.start() + 1; d = 0; k = i
        while True:
            if s[k] == '(': d += 1
            elif s[k] == ')':
                d -= 1
                if d == 0: break
            k += 1
        s = s[:i] + blk.rstrip("\n") + s[k + 1:]
    else:
        k = s.rstrip().rfind(")")
        s = s[:k].rstrip("\n") + "\n" + blk.rstrip("\n") + "\n)\n"
    open(p, "w", encoding="utf-8").write(s)


# ---------------------------------------------------------------- instancias
def g(v):
    """Alinha a origem do simbolo a grade de 1,27 mm (pinos ficam na grade)."""
    return round(round(v / 1.27) * 1.27, 2)


def prop(n, v, x, y, hide=False):
    h = "\t\t\t(hide yes)\n" if hide else ""
    return (f'\t\t(property "{n}" "{v}"\n\t\t\t(at {x} {y} 0)\n\t\t\t(show_name no)\n\t\t\t(do_not_autoplace no)\n{h}'
            f'\t\t\t(effects\n\t\t\t\t(font\n\t\t\t\t\t(size 1.27 1.27)\n\t\t\t\t)\n\t\t\t)\n\t\t)\n')


def instance(lib_id, ref, value, footprint, x, y, unit, pin_nums, sheet, half_h, desc=""):
    x, y = g(x), g(y)
    t = (f'\t(symbol\n\t\t(lib_id "{lib_id}")\n\t\t(at {x} {y} 0)\n\t\t(unit {unit})\n\t\t(body_style 1)\n\t\t(exclude_from_sim no)\n\t\t(in_bom yes)\n'
         f'\t\t(on_board yes)\n\t\t(in_pos_files yes)\n\t\t(dnp no)\n\t\t(uuid "{U()}")\n')
    t += prop("Reference", ref, x, round(y - half_h - 3, 2)) + prop("Value", value, x, round(y + half_h + 3, 2))
    t += prop("Footprint", footprint, x, y, True) + prop("Datasheet", "", x, y, True) + prop("Description", desc, x, y, True)
    for n in pin_nums:
        t += f'\t\t(pin "{n}"\n\t\t\t(uuid "{U()}")\n\t\t)\n'
    t += (f'\t\t(instances\n\t\t\t(project "foxcart"\n\t\t\t\t(path "/{sheet}"\n\t\t\t\t\t(reference "{ref}")\n\t\t\t\t\t(unit {unit})\n\t\t\t\t)\n\t\t\t)\n\t\t)\n\t)\n')
    return t


def at_pin(x, y, px, py):
    x, y = g(x), g(y)
    return round(x + px, 2), round(y - py, 2)


def lab(net, x, y, side):
    """side: 'L' (pino a esquerda, texto para a esquerda), 'R', 'T' (pino em cima), 'B' (embaixo)."""
    ang = {"L": 180, "R": 0, "T": 90, "B": 270}[side]
    return G.label(net, x, y, ang)


def build_sch(pins):
    s = open(FAM_SCH, encoding="utf-8").read()
    sheet = SHEET_UUID  # uuid da folha raiz (o mesmo do esqueleto original)

    def fam_block(lib_id):
        return "\t\t" + G.extract_block(s, f'(symbol "{lib_id}"')

    edge = edge_symbol(pins).replace('(symbol "MD_Edge_64"', '(symbol "foxcarts:MD_Edge_64"', 1)
    edge = "\n".join("\t" + l if l else l for l in edge.splitlines())
    libs = [edge.rstrip("\n")] + [fam_block(n) for n in ("Memory_Flash:SST39SF040", "74xx:74LS139", "Device:C", "Jumper:SolderJumper_3_Open")]
    head = (f'(kicad_sch\n\t(version 20260101)\n\t(generator "eeschema")\n\t(generator_version "10.0")\n\t(uuid {sheet})\n\t(paper "A2")\n'
            f'\t(lib_symbols\n' + "\n".join(libs) + "\n\t)\n")
    add = ""

    # J1 (conector)
    jx, jy = 60.0, 200.0
    add += instance("foxcarts:MD_Edge_64", "J1", "MD_Edge_64", "foxcarts:MD_Edge_64", jx, jy, 1, list(pins.keys()), sheet, 41.91)
    for key in pins:
        side, n = key[0], int(key[1:])
        px = -10.16 if side == "A" else 10.16
        x, y = at_pin(jx, jy, px, row_y(n))
        net = net_of(key, pins[key])
        if net is None:
            add += G.noconn(x, y)
        else:
            add += lab(net, x, y, "L" if side == "A" else "R")

    # flash U1..U4 (SST39SF040, PLCC-32 em soquete THT; mesmos numeros de pino do DIP-32, D33)
    FL = [  # (num, nome, px, py, lado)
        (1, "A18", -15.24, -15.24), (2, "A16", -15.24, -10.16), (3, "A15", -15.24, -7.62), (4, "A12", -15.24, 0),
        (5, "A7", -15.24, 12.7), (6, "A6", -15.24, 15.24), (7, "A5", -15.24, 17.78), (8, "A4", -15.24, 20.32),
        (9, "A3", -15.24, 22.86), (10, "A2", -15.24, 25.4), (11, "A1", -15.24, 27.94), (12, "A0", -15.24, 30.48),
        (13, "D0", 15.24, 30.48), (14, "D1", 15.24, 27.94), (15, "D2", 15.24, 25.4), (17, "D3", 15.24, 22.86),
        (18, "D4", 15.24, 20.32), (19, "D5", 15.24, 17.78), (20, "D6", 15.24, 15.24), (21, "D7", 15.24, 12.7),
        (22, "CE", -15.24, -25.4), (23, "A10", -15.24, 5.08), (24, "OE", -15.24, -27.94), (25, "A11", -15.24, 2.54),
        (26, "A9", -15.24, 7.62), (27, "A8", -15.24, 10.16), (28, "A13", -15.24, -2.54), (29, "A14", -15.24, -5.08),
        (30, "A17", -15.24, -12.7), (31, "PGM", -15.24, -20.32)]
    chips = [  # ref, x, byte alto?, rede de /CE, rede de /WE
        ("U1", 190.0, False, "nCE_P0", "nLWR"), ("U2", 270.0, True, "nCE_P0", "WE_HI"),
        ("U3", 350.0, False, "nCE_P1", "nLWR"), ("U4", 430.0, True, "nCE_P1", "WE_HI")]
    fy = 130.0
    for ref, fx, hi, nce, nwe in chips:
        add += instance("Memory_Flash:SST39SF040", ref, "SST39SF040-70-4C-NHE", "foxcarts:PLCC-32_THT-Socket", fx, fy, 1, list(range(1, 33)), sheet, 36.83,
                        "Flash 512 KB 5 V, PLCC-32 em soquete PLCC-32 THT (D33). Byte " + ("alto (D8-D15)" if hi else "baixo (D0-D7)"))
        for num, name, px, py in FL:
            x, y = at_pin(fx, fy, px, py)
            side = "L" if px < 0 else "R"
            m = re.fullmatch(r"A(\d+)", name)
            if m:
                net = f"A{int(m.group(1)) + 1}"      # A0 do chip = A1 do 68000
            elif re.fullmatch(r"D\d", name):
                net = f"D{int(name[1:]) + (8 if hi else 0)}"
            elif name == "CE": net = nce
            elif name == "OE": net = "nCAS0"
            else: net = nwe                           # PGM = /WE
            add += lab(net, x, y, side)
        add += lab("+5V", *at_pin(fx, fy, 0, 36.83), "T") + lab("GND", *at_pin(fx, fy, 0, -34.29), "B")

    # U5: 74HCT139 (simbolo 74LS139; mesma pinagem)
    u5x = 520.0
    u5 = [(1, 140.0, [1, 2, 3, 4, 5, 6, 7]), (2, 190.0, [9, 10, 11, 12, 13, 14, 15]), (3, 240.0, [8, 16])]
    for unit, uy, plist in u5:
        add += instance("74xx:74LS139", "U5", "74HCT139", "foxcarts:DIP-16_W7.62mm_Socket", u5x, uy, unit, plist, sheet, 12.7,
                        "Decodificador de par: /CE0 + A20 + A21 -> /CE dos pares (D34)")
    L = lambda px, py: at_pin(u5x, 140.0, px, py)
    add += lab("nCE0", *L(-12.7, -5.08), "L") + lab("A20", *L(-12.7, 0), "L") + lab("A21", *L(-12.7, 2.54), "L")
    add += lab("nCE_P0", *L(12.7, 2.54), "R") + lab("nCE_P1", *L(12.7, 0), "R")
    add += G.noconn(*L(12.7, -2.54)) + G.noconn(*L(12.7, -5.08))
    L = lambda px, py: at_pin(u5x, 190.0, px, py)   # metade B: entradas aterradas, /G em +5V, saidas livres
    add += lab("+5V", *L(-12.7, -5.08), "L") + lab("GND", *L(-12.7, 0), "L") + lab("GND", *L(-12.7, 2.54), "L")
    for py in (-5.08, -2.54, 0, 2.54): add += G.noconn(*L(12.7, py))
    L = lambda px, py: at_pin(u5x, 240.0, px, py)
    add += lab("+5V", *L(0, 12.7), "T") + lab("GND", *L(0, -12.7), "B")

    # desacoplamento C1..C5 (um por CI)
    for i, cx in enumerate((200.0, 280.0, 360.0, 440.0, 520.0), start=1):
        cy = 300.0
        add += instance("Device:C", f"C{i}", "100nF", "foxcarts:C_Disc_D5.0mm_W2.5mm_P5.00mm", cx, cy, 1, (1, 2), sheet, 3.81, "Unpolarized capacitor")
        add += lab("+5V", *at_pin(cx, cy, 0, 3.81), "T") + lab("GND", *at_pin(cx, cy, 0, -3.81), "B")

    # JP1: /WE do byte alto = /UWR (1-2) ou /LWR (2-3). Fechar UM lado antes de usar
    jpx, jpy = 300.0, 340.0
    add += instance("Jumper:SolderJumper_3_Open", "JP1", "WE alto: /UWR (1-2) ou /LWR (3-2)", "foxcarts:SolderJumper-3_P1.3mm_Open_Pad1.0x1.5mm", jpx, jpy, 1, (1, 2, 3), sheet, 3.81,
                    "Fechar um dos lados. Sem fechar, /WE dos chips de byte alto fica solto (D34)")
    add += lab("nUWR", *at_pin(jpx, jpy, -5.08, 0), "L") + lab("nLWR", *at_pin(jpx, jpy, 5.08, 0), "R") + lab("WE_HI", *at_pin(jpx, jpy, 0, -3.81), "B")

    tail = '\t(sheet_instances\n\t\t(path "/"\n\t\t\t(page "1")\n\t\t)\n\t)\n\t(embedded_fonts no)\n)\n'
    return head + add + tail


def main():
    pins = read_pinmap()
    update_symlib(pins)
    text = build_sch(pins)
    open(os.path.join(OUT_DIR, "foxcart.kicad_sch"), "w", encoding="utf-8").write(text)
    print("ok")


if __name__ == "__main__":
    main()
