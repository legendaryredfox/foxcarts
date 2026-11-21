#!/usr/bin/env python3
"""Confere a netlist do KiCad contra o pinmap.md da variante (famicom ou nes).

Uso: python3 -I tools/check_netlist.py [--board famicom|nes] [netlist.net]
Sem netlist, exporta com kicad-cli a partir de <board>/hardware-v1.0/foxcart.kicad_sch.
Padrão: famicom. Sai com código 1 e lista as divergências.
"""
import os, re, subprocess, sys, tempfile

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
BOARD = "famicom"
args = sys.argv[1:]
if "--board" in args:
    i = args.index("--board"); BOARD = args[i + 1]; del args[i:i + 2]
assert BOARD in ("famicom", "nes"), BOARD
NPINS = 60 if BOARD == "famicom" else 72
SCH = os.path.join(ROOT, BOARD, "hardware-v1.0", "foxcart.kicad_sch")
PINMAP = os.path.join(ROOT, BOARD, "docs", "pinmap.md")

SPECIAL_NES = {"CPU R/W": "CPU_RW", "PPU /RD": "PPU_nRD", "PPU /WR": "PPU_nWR", "PPU /A13": "PPU_nA13", "CIRAM /CE": "PPU_nA13",
               "/ROMSEL": "nROMSEL", "CIC toPak": "CIC_TOPAK", "CIC toMB": "CIC_TOMB", "CIC +RST": "CIC_RST", "CIC CLK": "CIC_CLK",
               "GND": "GND", "+5V": "+5V"}
NC_NES = ("/IRQ", "SYSTEM CLK", "M2")

SPECIAL = {"GND": "GND", "+5V": "+5V", "+5V (ver D-P1)": "+5V", "/IRQ": "nIRQ", "PPU /RD": "PPU_nRD",
           "PPU /WR": "PPU_nWR", "PPU /A13": "PPU_nA13", "/ROMSEL": "nROMSEL", "CPU R/W": "CPU_RW",
           "CIRAM /CE": "PPU_nA13", "M2": "M2",
           "Áudio da 2A03 (console→cartucho)": "AUDIO", "Áudio para o RF (cartucho→console)": "AUDIO"}

def expected_net(sig):
    if BOARD == "nes":
        if sig in NC_NES or sig.startswith("EXP"):
            return "NC"
        return SPECIAL_NES.get(sig, sig.replace(" ", "_"))
    if sig in SPECIAL:
        return SPECIAL[sig]
    return sig.replace(" ", "_")

def read_pinmap():
    exp = {}
    for line in open(PINMAP, encoding="utf-8"):
        m = re.match(r"\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|", line)
        if m and 1 <= int(m.group(1)) <= NPINS:
            exp[int(m.group(1))] = expected_net(m.group(2))
    return exp

def read_nets(path):
    import xml.etree.ElementTree as ET
    nets = {}
    for n in ET.parse(path).getroot().iter("net"):
        name = n.get("name", "").lstrip("/")
        nets.setdefault(name, []).extend((x.get("ref"), x.get("pin")) for x in n.iter("node"))
    return nets

def main():
    problems = []
    if args:
        net = args[0]
    else:
        net = os.path.join(tempfile.mkdtemp(), "foxcart.net")
        subprocess.run(["kicad-cli", "sch", "export", "netlist", "--format", "kicadxml", "--output", net, SCH], check=True, capture_output=True)
    nets = read_nets(net)
    pin2net = {}
    for n, nodes in nets.items():
        for ref, pin in nodes:
            pin2net[(ref, pin)] = n
    exp = read_pinmap()
    if len(exp) != NPINS:
        problems.append(f"pinmap.md: esperava {NPINS} pinos, achei {len(exp)}")
    # 1) pinos dos fingers
    for p, e in sorted(exp.items()):
        got = pin2net.get(("J1", str(p)))
        if e in ("nIRQ", "M2", "NC"):  # pinos deixados sem ligação na fase 1
            if got not in (None, e) and not str(got).startswith("unconnected"):
                problems.append(f"J1 pino {p}: esperado sem ligação, achei {got}")
            continue
        if got != e:
            problems.append(f"J1 pino {p}: esperado {e}, achei {got}")
    # 2) VCC/GND dos CIs
    ics = [("U1", "32", "16"), ("U2", "28", "14"), ("U3", "20", "10"), ("U4", "16", "8"), ("U5", "14", "7"), ("U6", "14", "7")]
    if BOARD == "nes":
        ics += [("U7", "16", "8"), ("U8", "8", "4")]
        for pn in ("3", "4", "11", "12", "13", "14", "15"):  # demais GND do CIC DIP-16
            if pin2net.get(("U7", pn)) != "GND": problems.append(f"U7 pino {pn} (GND do CIC): {pin2net.get(('U7', pn))}")
    for ref, vcc, gnd in ics:
        if pin2net.get((ref, vcc)) != "+5V": problems.append(f"{ref} pino {vcc} (VCC): {pin2net.get((ref, vcc))}")
        if pin2net.get((ref, gnd)) != "GND": problems.append(f"{ref} pino {gnd} (GND): {pin2net.get((ref, gnd))}")
    # 3) /WE /OE /CE da flash e da SRAM só das fontes previstas
    def members(n): return set(nets.get(n, []))
    jp = {"nROMSEL": "44", "PPU_nWR": "47", "PPU_nRD": "17", "PPU_A13": "56"} if BOARD == "famicom" else \
         {"nROMSEL": "50", "PPU_nWR": "56", "PPU_nRD": "21", "PPU_A13": "65"}
    allowed = {
        "nFWE":  {("U1", "31"), ("U4", "4")},
        "nFOE":  {("U1", "24"), ("U4", "11")},
        "nROMSEL": {("J1", jp["nROMSEL"]), ("U1", "22"), ("U4", "1"), ("U4", "15")},
        "nLATCH_CLK": {("U3", "11"), ("U4", "6")},
        "PPU_nWR": {("J1", jp["PPU_nWR"]), ("U2", "27")},
        "PPU_nRD": {("J1", jp["PPU_nRD"]), ("U2", "22")},
        "PPU_A13": {("J1", jp["PPU_A13"]), ("U2", "20")},
    }
    if BOARD == "nes":  # CIC original (U7) e clone (U8) nas mesmas redes; so um montado por vez (D-N1)
        allowed.update({
            "CIC_TOPAK": {("J1", "34"), ("U7", "2"), ("U8", "6")},
            "CIC_TOMB": {("J1", "35"), ("U7", "1"), ("U8", "5")},
            "CIC_CLK": {("J1", "71"), ("U7", "6"), ("U8", "2")},
            "CIC_RST": {("J1", "70"), ("U7", "7"), ("U8", "7")},
        })
    for n, a in allowed.items():
        if members(n) != a:
            problems.append(f"net {n}: esperado {sorted(a)}, achei {sorted(members(n))}")
    if problems:
        print("DIVERGÊNCIAS:")
        for p in problems: print(" -", p)
        return 1
    print(f"check_netlist ({BOARD}): OK ({NPINS} pinos do conector, alimentação dos CIs, /WE /OE /CE" + (", CIC" if BOARD == "nes" else "") + ")")
    return 0

if __name__ == "__main__":
    sys.exit(main())
