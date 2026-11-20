#!/usr/bin/env python3
"""Confere a netlist do KiCad contra famicom/docs/pinmap.md.

Uso: python3 -I tools/check_netlist.py [netlist.net]
Sem argumento, exporta com kicad-cli a partir de famicom/hardware-v1.0/foxcart.kicad_sch.
Sai com código 1 e lista as divergências.
"""
import os, re, subprocess, sys, tempfile

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SCH = os.path.join(ROOT, "famicom", "hardware-v1.0", "foxcart.kicad_sch")
PINMAP = os.path.join(ROOT, "famicom", "docs", "pinmap.md")

SPECIAL = {"GND": "GND", "+5V": "+5V", "+5V (ver D-P1)": "+5V", "/IRQ": "nIRQ", "PPU /RD": "PPU_nRD",
           "PPU /WR": "PPU_nWR", "PPU /A13": "PPU_nA13", "/ROMSEL": "nROMSEL", "CPU R/W": "CPU_RW",
           "CIRAM /CE": "PPU_nA13", "M2": "M2",
           "Áudio da 2A03 (console→cartucho)": "AUDIO", "Áudio para o RF (cartucho→console)": "AUDIO"}

def expected_net(sig):
    if sig in SPECIAL:
        return SPECIAL[sig]
    return sig.replace(" ", "_")

def read_pinmap():
    exp = {}
    for line in open(PINMAP, encoding="utf-8"):
        m = re.match(r"\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|", line)
        if m and 1 <= int(m.group(1)) <= 60:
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
    if len(sys.argv) > 1:
        net = sys.argv[1]
    else:
        net = os.path.join(tempfile.mkdtemp(), "foxcart.net")
        subprocess.run(["kicad-cli", "sch", "export", "netlist", "--format", "kicadxml", "--output", net, SCH], check=True, capture_output=True)
    nets = read_nets(net)
    pin2net = {}
    for n, nodes in nets.items():
        for ref, pin in nodes:
            pin2net[(ref, pin)] = n
    exp = read_pinmap()
    if len(exp) != 60:
        problems.append(f"pinmap.md: esperava 60 pinos, achei {len(exp)}")
    # 1) pinos dos fingers
    for p, e in sorted(exp.items()):
        got = pin2net.get(("J1", str(p)))
        if e == "nIRQ" or e == "M2":  # pinos deixados sem ligação na fase 1
            if got not in (None, e) and not str(got).startswith("unconnected"):
                problems.append(f"J1 pino {p}: esperado sem ligação, achei {got}")
            continue
        if got != e:
            problems.append(f"J1 pino {p}: esperado {e}, achei {got}")
    # 2) VCC/GND dos CIs
    for ref, vcc, gnd in [("U1", "32", "16"), ("U2", "28", "14"), ("U3", "20", "10"), ("U4", "16", "8"), ("U5", "14", "7"), ("U6", "14", "7")]:
        if pin2net.get((ref, vcc)) != "+5V": problems.append(f"{ref} pino {vcc} (VCC): {pin2net.get((ref, vcc))}")
        if pin2net.get((ref, gnd)) != "GND": problems.append(f"{ref} pino {gnd} (GND): {pin2net.get((ref, gnd))}")
    # 3) /WE /OE /CE da flash e da SRAM só das fontes previstas
    def members(n): return set(nets.get(n, []))
    allowed = {
        "nFWE":  {("U1", "31"), ("U4", "4")},
        "nFOE":  {("U1", "24"), ("U4", "11")},
        "nROMSEL": {("J1", "44"), ("U1", "22"), ("U4", "1"), ("U4", "15")},
        "nLATCH_CLK": {("U3", "11"), ("U4", "6")},
        "PPU_nWR": {("J1", "47"), ("U2", "27")},
        "PPU_nRD": {("J1", "17"), ("U2", "22")},
        "PPU_A13": {("J1", "56"), ("U2", "20")},
    }
    for n, a in allowed.items():
        if members(n) != a:
            problems.append(f"net {n}: esperado {sorted(a)}, achei {sorted(members(n))}")
    if problems:
        print("DIVERGÊNCIAS:")
        for p in problems: print(" -", p)
        return 1
    print("check_netlist: OK (60 pinos do conector, alimentação dos CIs, /WE /OE /CE)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
