#!/usr/bin/env python3
"""Gera os arquivos NES (fase 9): footprint, símbolos e esquemático.

Saídas:
  _lib/foxcarts.pretty/NES_Edge_72.kicad_mod
  _lib/foxcarts.pretty/DIP-8_W7.62mm_Socket.kicad_mod   (cópia da biblioteca oficial do KiCad)
  _lib/foxcarts.kicad_sym                               (acrescenta NES_Edge_72 e CIC_10NES_DIP16, se faltarem)
  nes/hardware-v1.0/foxcart.kicad_sch                   (derivado do esquemático do Famicom)
  nes/hardware-v1.0/foxcart.kicad_pro                   (cópia mínima do projeto do Famicom)

Medidas dos contatos: Gumball2415/NES-Famicom-Cartridge-Dimensions, placa NES-EWROM-01
(TAPR OHL v1.0, Copyright 2007 TAPR, http://www.tapr.org/OHL), recriadas aqui, não copiadas.
Pinagem: nes/docs/pinmap.md (fonte da verdade). CIC: nes/docs/cic.md.
Uso: python3 -I tools/gen_nes.py
"""
import os, re, shutil, uuid

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
LIB = os.path.join(ROOT, "_lib")
PRETTY = os.path.join(LIB, "foxcarts.pretty")
FAM_SCH = os.path.join(ROOT, "famicom", "hardware-v1.0", "foxcart.kicad_sch")
NES_DIR = os.path.join(ROOT, "nes", "hardware-v1.0")
PINMAP = os.path.join(ROOT, "nes", "docs", "pinmap.md")

def U(): return str(uuid.uuid4())

# ---------------------------------------------------------------- pinagem
SPECIAL = {"GND": "GND", "+5V": "+5V", "CPU R/W": "CPU_RW", "PPU /RD": "PPU_nRD", "PPU /WR": "PPU_nWR",
           "PPU /A13": "PPU_nA13", "CIRAM /CE": "PPU_nA13", "/ROMSEL": "nROMSEL",
           "CIC toPak": "CIC_TOPAK", "CIC toMB": "CIC_TOMB", "CIC +RST": "CIC_RST", "CIC CLK": "CIC_CLK"}
NC_SIGNALS = ("/IRQ", "SYSTEM CLK", "M2")  # EXP n tambem fica sem ligacao

def read_pinmap():
    pins = {}
    for line in open(PINMAP, encoding="utf-8"):
        m = re.match(r"\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|", line)
        if m and 1 <= int(m.group(1)) <= 72:
            pins[int(m.group(1))] = m.group(2)
    assert len(pins) == 72, len(pins)
    return pins

def net_of(sig):
    if sig in NC_SIGNALS or sig.startswith("EXP"):
        return None
    return SPECIAL.get(sig, sig.replace(" ", "_"))

# ---------------------------------------------------------------- footprint
def gen_footprint():
    def x_of(n):
        k = n if n <= 36 else n - 36
        if k == 1: return 44.25
        if k == 36: return -44.25
        return 41.25 - 2.5 * (k - 2)
    L = ['(footprint "NES_Edge_72"', '\t(version 20260206)', '\t(generator "gen_nes.py")', '\t(layer "F.Cu")',
         '\t(descr "Contatos de borda NES, 72 pinos (36 por face), passo 2,50 mm, fingers 2 x 12 mm (alimentacao 3 x 12 mm). Medidas: Gumball2415/NES-Famicom-Cartridge-Dimensions, placa NES-EWROM-01 (TAPR OHL v1.0, Copyright 2007 TAPR, http://www.tapr.org/OHL). Origem: centro da aba, y=0 no inicio da aba; borda de insercao em y=14,5.")',
         '\t(tags "NES edge connector 72 pin")',
         '\t(property "Reference" "J**" (at 0 -2 0) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))',
         '\t(property "Value" "NES_Edge_72" (at 0 16.5 0) (layer "F.Fab") (effects (font (size 1 1) (thickness 0.15))))',
         '\t(attr exclude_from_bom)']
    for n in range(1, 73):
        k = n if n <= 36 else n - 36
        w = 3 if k in (1, 36) else 2
        layer = "F.Cu" if n <= 36 else "B.Cu"
        L.append(f'\t(pad "{n}" connect rect (at {x_of(n):.2f} 7.5) (size {w} 12) (layers "{layer}"))')
    L.append('\t(fp_poly (pts (xy 46.75 14.5) (xy -46.75 14.5) (xy -46.75 3.5) (xy 46.75 3.5)) (stroke (width 0.1) (type solid)) (fill yes) (layer "B.Mask"))')
    L.append('\t(fp_poly (pts (xy 46.75 14.5) (xy -46.75 14.5) (xy -46.75 8) (xy 46.75 8)) (stroke (width 0.1) (type solid)) (fill yes) (layer "F.Mask"))')
    for x1, y1, x2, y2 in [(-46.75, 0, 46.75, 0), (-46.75, 0, -46.75, 14.5), (46.75, 0, 46.75, 14.5), (-46.75, 14.5, 46.75, 14.5)]:
        L.append(f'\t(fp_line (start {x1} {y1}) (end {x2} {y2}) (stroke (width 0.1) (type default)) (layer "Dwgs.User"))')
    L.append('\t(fp_text user "borda de insercao: chanfro" (at 0 13.2 0) (layer "Dwgs.User") (effects (font (size 0.8 0.8) (thickness 0.1))))')
    L.append(')')
    open(os.path.join(PRETTY, "NES_Edge_72.kicad_mod"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    shutil.copy("/usr/share/kicad/footprints/Package_DIP.pretty/DIP-8_W7.62mm_Socket.kicad_mod", PRETTY)

# ---------------------------------------------------------------- simbolos
def pin_text(typ, x, y, ang, name, num, hide_name=False):
    return (f'\t\t\t(pin {typ} line\n\t\t\t\t(at {x} {y} {ang})\n\t\t\t\t(length 2.54)\n'
            f'\t\t\t\t(name "{name}"\n\t\t\t\t\t(effects\n\t\t\t\t\t\t(font\n\t\t\t\t\t\t\t(size 1 1)\n\t\t\t\t\t\t)\n\t\t\t\t\t)\n\t\t\t\t)\n'
            f'\t\t\t\t(number "{num}"\n\t\t\t\t\t(effects\n\t\t\t\t\t\t(font\n\t\t\t\t\t\t\t(size 1 1)\n\t\t\t\t\t\t)\n\t\t\t\t\t)\n\t\t\t\t)\n\t\t\t)\n')

def prop(name, val, x, y, hide=False):
    h = "\t\t\t(hide yes)\n" if hide else ""
    return (f'\t\t(property "{name}" "{val}"\n\t\t\t(at {x} {y} 0)\n\t\t\t(show_name no)\n\t\t\t(do_not_autoplace no)\n{h}'
            f'\t\t\t(effects\n\t\t\t\t(font\n\t\t\t\t\t(size 1.27 1.27)\n\t\t\t\t)\n\t\t\t)\n\t\t)\n')

def sym_block(name, ref, value, footprint, desc, half_w, half_h, pins, in_bom):
    t = f'\t(symbol "{name}"\n\t\t(exclude_from_sim no)\n\t\t(in_bom {in_bom})\n\t\t(on_board yes)\n\t\t(in_pos_files yes)\n\t\t(duplicate_pin_numbers_are_jumpers no)\n'
    t += prop("Reference", ref, 0, half_h + 2.54) + prop("Value", value, 0, -half_h - 2.54)
    t += prop("Footprint", footprint, 0, 0, True) + prop("Datasheet", "", 0, 0, True) + prop("Description", desc, 0, 0, True)
    t += (f'\t\t(symbol "{name}_0_1"\n\t\t\t(rectangle\n\t\t\t\t(start {-half_w} {half_h})\n\t\t\t\t(end {half_w} {-half_h})\n'
          f'\t\t\t\t(stroke\n\t\t\t\t\t(width 0.254)\n\t\t\t\t\t(type default)\n\t\t\t\t)\n\t\t\t\t(fill\n\t\t\t\t\t(type background)\n\t\t\t\t)\n\t\t\t)\n\t\t)\n')
    t += f'\t\t(symbol "{name}_1_1"\n' + "".join(pins) + '\t\t)\n\t\t(embedded_fonts no)\n\t)\n'
    return t

NES_PIN_Y = lambda n: 44.45 - 2.54 * ((n - 1) if n <= 36 else (n - 37))
def nes_symbol(pins):
    P = []
    for n in range(1, 73):
        sig = pins[n]
        name = net_of(sig) or sig.replace(" ", "")
        typ = "power_out" if n in (1, 36) else "passive"  # so um driver de GND (pino 1); o 72 e passivo
        if n <= 36: P.append(pin_text(typ, -10.16, round(NES_PIN_Y(n), 2), 0, name, n))
        else: P.append(pin_text(typ, 10.16, round(NES_PIN_Y(n), 2), 180, name, n))
    return sym_block("NES_Edge_72", "J", "NES_Edge_72", "foxcarts:NES_Edge_72",
                     "Contatos de borda NES 72 pinos. Pinos 1-36 lado da etiqueta (esquerda), 37-72 lado traseiro (direita). Fonte: nes/docs/pinmap.md",
                     7.62, 45.72, P, "no")

CIC_PINS = [  # (num, nome, tipo, lado, linha)
    (1, "DATA_OUT", "output", "L", 0), (2, "DATA_IN", "input", "L", 1), (3, "SEED", "input", "L", 2), (4, "LOCK_KEY", "input", "L", 3),
    (5, "NC", "no_connect", "L", 4), (6, "CLK", "input", "L", 5), (7, "RESET", "input", "L", 6), (8, "GND", "power_in", "L", 7),
    (16, "VCC", "power_in", "R", 0), (15, "GND", "power_in", "R", 1), (14, "GND", "power_in", "R", 2), (13, "GND", "power_in", "R", 3),
    (12, "SPEED_B", "input", "R", 4), (11, "SPEED_A", "input", "R", 5), (10, "SLAVE_RESET", "output", "R", 6), (9, "~{HOST_RESET}", "output", "R", 7)]
def cic_row_y(row): return round(8.89 - 2.54 * row, 2)
def cic_symbol():
    P = []
    for num, name, typ, side, row in CIC_PINS:
        if side == "L": P.append(pin_text(typ, -10.16, cic_row_y(row), 0, name, num))
        else: P.append(pin_text(typ, 10.16, cic_row_y(row), 180, name, num))
    return sym_block("CIC_10NES_DIP16", "U", "CIC_10NES", "foxcarts:DIP-16_W7.62mm_Socket",
                     "CIC (10NES lockout), DIP-16, lado cartucho (key). Pinagem: nesdev 'CIC lockout chip pinout'; ligacao no cartucho: nes/docs/cic.md",
                     7.62, 11.43, P, "yes")

TINY_PINS = [  # (num, nome, tipo, lado, linha)
    (1, "~{RESET}/PB5", "bidirectional", "L", 0), (2, "PB3", "bidirectional", "L", 1), (3, "PB4", "bidirectional", "L", 2), (4, "GND", "power_in", "L", 3),
    (8, "VCC", "power_in", "R", 0), (7, "PB2", "bidirectional", "R", 1), (6, "PB1", "bidirectional", "R", 2), (5, "PB0", "bidirectional", "R", 3)]
def tiny_row_y(row): return round(3.81 - 2.54 * row, 2)
def tiny_symbol():
    P = []
    for num, name, typ, side, row in TINY_PINS:
        if side == "L": P.append(pin_text(typ, -10.16, tiny_row_y(row), 0, name, num))
        else: P.append(pin_text(typ, 10.16, tiny_row_y(row), 180, name, num))
    return sym_block("ATtiny13A_DIP8", "U", "ATtiny13A-PU", "foxcarts:DIP-8_W7.62mm_Socket",
                     "ATtiny13A em DIP-8 (clone de CIC, krikzz/avrciczz). Pinagem: datasheet Microchip; uso: nes/docs/cic.md",
                     7.62, 6.35, P, "yes")

def update_symlib(pins):
    p = os.path.join(LIB, "foxcarts.kicad_sym")
    s = open(p, encoding="utf-8").read()
    for name, blk in (("NES_Edge_72", nes_symbol(pins)), ("CIC_10NES_DIP16", cic_symbol()), ("ATtiny13A_DIP8", tiny_symbol())):
        m = re.search(r'\n\t\(symbol "%s"\n' % name, s)
        if m:  # substitui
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

def extract_block(text, start_pat):
    i = text.index(start_pat); d = 0; k = i
    while True:
        if text[k] == '(': d += 1
        elif text[k] == ')':
            d -= 1
            if d == 0: break
        k += 1
    return text[i:k + 1]

# ---------------------------------------------------------------- esquematico
def label(name, x, y, ang):
    j = "right bottom" if ang == 180 else ("left bottom" if ang in (0, 90) else "right bottom")
    return (f'\t(label "{name}"\n\t\t(at {x} {y} {ang})\n\t\t(effects\n\t\t\t(font\n\t\t\t\t(size 1.27 1.27)\n\t\t\t)\n\t\t\t(justify {j})\n\t\t)\n\t\t(uuid "{U()}")\n\t)\n')

def noconn(x, y): return f'\t(no_connect\n\t\t(at {x} {y})\n\t\t(uuid "{U()}")\n\t)\n'

def instance(lib_id, ref, value, footprint, x, y, pin_nums, sheet, extra_desc=""):
    def pr(n, v, dx, dy, hide=False, just=""):
        h = "\t\t\t(hide yes)\n" if hide else ""
        return (f'\t\t(property "{n}" "{v}"\n\t\t\t(at {dx} {dy} 0)\n\t\t\t(show_name no)\n\t\t\t(do_not_autoplace no)\n{h}'
                f'\t\t\t(effects\n\t\t\t\t(font\n\t\t\t\t\t(size 1.27 1.27)\n\t\t\t\t)\n{just}\t\t\t)\n\t\t)\n')
    t = (f'\t(symbol\n\t\t(lib_id "{lib_id}")\n\t\t(at {x} {y} 0)\n\t\t(unit 1)\n\t\t(body_style 1)\n\t\t(exclude_from_sim no)\n\t\t(in_bom yes)\n'
         f'\t\t(on_board yes)\n\t\t(in_pos_files yes)\n\t\t(dnp no)\n\t\t(uuid "{U()}")\n')
    t += pr("Reference", ref, x - 7.62, y - 14, False) + pr("Value", value, x - 7.62, y + 14, False)
    t += pr("Footprint", footprint, x, y, True) + pr("Datasheet", "", x, y, True) + pr("Description", extra_desc, x, y, True)
    for n in pin_nums: t += f'\t\t(pin "{n}"\n\t\t\t(uuid "{U()}")\n\t\t)\n'
    t += (f'\t\t(instances\n\t\t\t(project "foxcart"\n\t\t\t\t(path "/{sheet}"\n\t\t\t\t\t(reference "{ref}")\n\t\t\t\t\t(unit 1)\n\t\t\t\t)\n\t\t\t)\n\t\t)\n\t)\n')
    return t

def gen_schematic(pins):
    s = open(FAM_SCH, encoding="utf-8").read()
    old_sheet = re.search(r'\(uuid ([0-9a-f-]{36})\)\s*\(paper', s).group(1)
    sheet = U()
    s = s.replace(old_sheet, sheet)
    # 1) simbolo do conector na lib_symbols
    a = s.index('\t\t(symbol "foxcarts:Famicom_Edge_60"')
    blk = extract_block(s, '(symbol "foxcarts:Famicom_Edge_60"')
    nes_blk = nes_symbol(pins)
    nes_blk = nes_blk.replace('(symbol "NES_Edge_72"', '(symbol "foxcarts:NES_Edge_72"', 1)
    nes_blk = "\n".join("\t" + l if l else l for l in nes_blk.splitlines())
    s = s[:a] + nes_blk.rstrip("\n").lstrip("\t").join(["\t\t", ""]) + s[a + len(blk) + 2:]
    # 2) simbolos novos (CIC e ATtiny13A)
    cic = cic_symbol().replace('(symbol "CIC_10NES_DIP16"', '(symbol "foxcarts:CIC_10NES_DIP16"', 1)
    cic = "\n".join("\t" + l for l in cic.splitlines())
    tiny = tiny_symbol().replace('(symbol "ATtiny13A_DIP8"', '(symbol "foxcarts:ATtiny13A_DIP8"', 1)
    tiny = "\n".join("\t" + l for l in tiny.splitlines())
    # localizar o fim real de lib_symbols
    j = s.index("(lib_symbols"); d = 0; k = j
    while True:
        if s[k] == '(': d += 1
        elif s[k] == ')':
            d -= 1
            if d == 0: break
        k += 1
    s = s[:k] + "\n" + cic.rstrip("\n") + "\n" + tiny.rstrip("\n") + "\n\t" + s[k:]
    # 3) instancia e rotulos do J1
    m = re.search(r'\t\(symbol\n\t\t\(lib_id "foxcarts:Famicom_Edge_60"\)', s)
    i0 = m.start(); d = 0; k = i0 + 1
    while True:
        if s[k] == '(': d += 1
        elif s[k] == ')':
            d -= 1
            if d == 0: break
        k += 1
    j1 = s[i0:k + 2]
    j1 = j1.replace("foxcarts:Famicom_Edge_60", "foxcarts:NES_Edge_72").replace('"Famicom_Edge_60"', '"NES_Edge_72"')
    j1 = re.sub(r'\(uuid "[0-9a-f-]{36}"\)', lambda m_: f'(uuid "{U()}")', j1, count=1)
    # pinos da instancia: refaz a lista de pinos
    j1 = re.sub(r'\t\t\(pin "\d+"\n\t\t\t\(uuid "[0-9a-f-]{36}"\)\n\t\t\)\n', "", j1)
    j1 = j1.replace("\t\t(instances", "".join(f'\t\t(pin "{n}"\n\t\t\t(uuid "{U()}")\n\t\t)\n' for n in range(1, 73)) + "\t\t(instances", 1)
    j1 = j1.replace("(at 50.8 87.63 0)", "(at 50.8 80.01 0)").replace("(at 50.8 166.37 0)", "(at 50.8 174.0 0)")
    s = s[:i0] + j1 + s[k + 2:]
    # remove rotulos e no_connect que estavam nos pinos do J1 (x = 40.64 / 60.96)
    def drop(pattern, xg):
        nonlocal s
        out = []; pos = 0
        for mm in re.finditer(pattern, s):
            x = float(mm.group(xg))
            if abs(x - 40.64) < 0.01 or abs(x - 60.96) < 0.01:
                st = mm.start(); d = 0; kk = st
                while True:
                    if s[kk] == '(': d += 1
                    elif s[kk] == ')':
                        d -= 1
                        if d == 0: break
                    kk += 1
                out.append((st, kk + 2))  # do tab inicial ate o \n final
        for a_, b_ in reversed(out): s = s[:a_] + s[b_:]
    drop(r'\t\(label "([^"]+)"\s*\(at ([\d.]+) ([\d.]+) \d+\)', 2)
    drop(r'\t\(no_connect\s*\(at ([\d.]+) ([\d.]+)\)', 1)
    return s, sheet

def build():
    pins = read_pinmap()
    gen_footprint()
    update_symlib(pins)
    s, sheet = gen_schematic_full(pins)
    os.makedirs(NES_DIR, exist_ok=True)
    open(os.path.join(NES_DIR, "foxcart.kicad_sch"), "w", encoding="utf-8").write(s)
    print("ok")

def gen_schematic_full(pins):
    s, sheet = gen_schematic(pins)
    add = ""
    # rotulos / no_connect do J1 (ancorado em (50.8, 127))
    for n in range(1, 73):
        y = round(127 - NES_PIN_Y(n), 2)
        net = net_of(pins[n])
        if n <= 36: x, ang = 40.64, 180
        else: x, ang = 60.96, 0
        if net is None: add += noconn(x, y)
        else: add += label(net, x, y, ang)
    # CIC original (U7) e clone (U8), C7/C8
    ux, uy = 441.96, 101.6
    add += instance("foxcarts:CIC_10NES_DIP16", "U7", "CIC 3193/6113 (original, opcional)", "foxcarts:DIP-16_W7.62mm_Socket", ux, uy, range(1, 17), sheet,
                    "CIC original em soquete; so um de U7/U8 montado por vez (D-N1)")
    cmap = {1: "CIC_TOMB", 2: "CIC_TOPAK", 3: "GND", 4: "GND", 6: "CIC_CLK", 7: "CIC_RST", 8: "GND", 16: "+5V", 15: "GND", 14: "GND", 13: "GND", 12: "GND", 11: "GND"}
    for num, name, typ, side, row in CIC_PINS:
        y = round(uy - cic_row_y(row), 2)
        x, ang = (ux - 10.16, 180) if side == "L" else (ux + 10.16, 0)
        if num in cmap: add += label(cmap[num], x, y, ang)
        else: add += noconn(x, y)
    ax, ay = 441.96, 170.18
    add += instance("foxcarts:ATtiny13A_DIP8", "U8", "ATtiny13A-PU (clone de CIC, alternativa)", "foxcarts:DIP-8_W7.62mm_Socket", ax, ay, range(1, 9), sheet,
                    "Clone de CIC em ATtiny13A; so um de U7/U8 montado por vez (D-N1). Programar fora do cartucho")
    for num, name, typ, side, row in TINY_PINS:
        net = {2: None, 4: "GND", 8: "+5V", 5: "CIC_TOMB", 6: "CIC_TOPAK", 7: "CIC_RST", 1: None, 3: None}[num]
        # no clone de krikzz: pino 2 = clk (NES-71), 3 = led, 5 = dout (35), 6 = din (34), 7 = rst (70); ver cic.md
        net = {1: None, 2: "CIC_CLK", 3: None, 4: "GND", 5: "CIC_TOMB", 6: "CIC_TOPAK", 7: "CIC_RST", 8: "+5V"}[num]
        y = round(ay - tiny_row_y(row), 2)
        x, ang = (ax - 10.16, 180) if side == "L" else (ax + 10.16, 0)
        add += label(net, x, y, ang) if net else noconn(x, y)
    for ref, cx, cy in (("C7", 481.33, 101.6), ("C8", 481.33, 170.18)):
        add += instance("Device:C", ref, "100nF", "foxcarts:C_Disc_D5.0mm_W2.5mm_P5.00mm", cx, cy, (1, 2), sheet, "Unpolarized capacitor")
        add += label("+5V", cx, round(cy - 3.81, 2), 90) + label("GND", cx, round(cy + 3.81, 2), 270)
    k = s.index("\t(sheet_instances")
    return s[:k] + add + s[k:], sheet

if __name__ == "__main__":
    build()
