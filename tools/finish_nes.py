#!/usr/bin/env python3
"""Acabamento do layout NES depois do roteamento (nao apaga trilhas): ajusta as zonas de GND e liga pads de GND
isolados a zona com conexao solida. Rodar com /usr/bin/python3. Idempotente."""
import os
import pcbnew

PCB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "nes", "hardware-v1.0", "foxcart.kicad_pcb")
mm = pcbnew.FromMM
SOLID = [("U3", "10"), ("U8", "4"), ("C4", "2"), ("U1", "16"), ("U7", "8"), ("C1", "2"), ("U4", "13")]  # pads de GND sem ligacao termica suficiente

def stitch(b):
    """Uma via de GND (0,6/0,3) em cada pedaco de zona isolado, em ponto coberto pelas duas faces."""
    for v in [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_VIA_T and getattr(t, "_stitch", False)]:
        pass
    # remove vias de GND coladas em furo de pad ou em outra via (de rodadas anteriores)
    pads = [(p.GetPosition().x, p.GetPosition().y) for f in b.GetFootprints() for p in f.Pads() if p.GetDrillSize().x > 0]
    near = lambda a, c, d: (a[0] - c[0]) ** 2 + (a[1] - c[1]) ** 2 < (mm(d)) ** 2
    vias = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_VIA_T]
    for v in vias:
        if v.GetNetname() != "/GND":
            continue
        pv = (v.GetPosition().x, v.GetPosition().y)
        if any(near(pv, q, 1.2) for q in pads) or any(o is not v and near(pv, (o.GetPosition().x, o.GetPosition().y), 0.8) for o in vias):
            b.RemoveNative(v)
    pcbnew.ZONE_FILLER(b).Fill(b.Zones())
    zs = {}
    for z in b.Zones():
        if z.GetIsRuleArea() or z.GetNetname() != "/GND":
            continue
        for lay in (pcbnew.F_Cu, pcbnew.B_Cu):
            if z.IsOnLayer(lay):
                zs[lay] = z
    gnd = b.FindNet("/GND")
    def mkring(r):
        return [(0.0, 0.0)] + [(r * c, r * s_) for c, s_ in ((1, 0), (0.7071, 0.7071), (0, 1), (-0.7071, 0.7071), (-1, 0), (-0.7071, -0.7071), (0, -1), (0.7071, -0.7071))]
    def inside(poly, x, y, ring, idx=-1):
        return all(poly.Contains(pcbnew.VECTOR2I(mm(x + dx), mm(y + dy)), idx) for dx, dy in ring)
    added = 0
    for lay, other in ((pcbnew.B_Cu, pcbnew.F_Cu), (pcbnew.F_Cu, pcbnew.B_Cu)):
        polys = zs[lay].GetFilledPolysList(lay)
        opp = zs[other].GetFilledPolysList(other)
        for i in range(polys.OutlineCount()):
            bb = polys.Outline(i).BBox()
            # ja existe via ou pad de GND (furo passante) dentro deste pedaco? entao esta ligado as duas faces
            if any(t.Type() == pcbnew.PCB_VIA_T and t.GetNetname() == "/GND" and polys.Contains(t.GetPosition(), i) for t in b.GetTracks()):
                continue
            if bb.GetWidth() * bb.GetHeight() / 1e12 < 0.3:
                continue
            x1, y1 = bb.GetX() / 1e6, bb.GetY() / 1e6
            x2, y2 = x1 + bb.GetWidth() / 1e6, y1 + bb.GetHeight() / 1e6
            done = False
            for rr, dp, dv in ((0.45, 1.4, 1.0), (0.35, 1.1, 0.8), (0.3, 0.9, 0.7)):
                ring = mkring(rr)
                yy = y1
                while yy <= y2 and not done:
                    xx = x1
                    while xx <= x2 and not done:
                        pt = (mm(xx), mm(yy))
                        free = not any(near(pt, q, dp) for q in pads) and not any(
                            near(pt, (o.GetPosition().x, o.GetPosition().y), dv) for o in b.GetTracks() if o.Type() == pcbnew.PCB_VIA_T)
                        if free and inside(polys, xx, yy, ring, i) and inside(opp, xx, yy, ring):
                            v = pcbnew.PCB_VIA(b)
                            v.SetPosition(pcbnew.VECTOR2I(mm(xx), mm(yy))); v.SetWidth(mm(0.6)); v.SetDrill(mm(0.3))
                            v.SetViaType(pcbnew.VIATYPE_THROUGH); v.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu); v.SetNet(gnd)
                            b.Add(v); added += 1; done = True
                        xx += 0.25
                    yy += 0.25
                if done:
                    break
            if not done:
                has_pad = any(p_.GetNetname() == "/GND" and polys.Contains(p_.GetPosition(), i) for f in b.GetFootprints() for p_ in f.Pads())
                if has_pad:
                    print("pedaco com pad de GND, sem via (ligado pelo pad):", lay, i, round(x1, 1), round(y1, 1))
                else:  # tira de cobre solta e sem lugar para via: proibe o preenchimento ali
                    k = pcbnew.ZONE(b)
                    k.SetIsRuleArea(True); k.SetZoneName("sem_cobre_%d_%d" % (lay, i))
                    k.SetDoNotAllowZoneFills(True); k.SetDoNotAllowTracks(False); k.SetDoNotAllowVias(False)
                    k.SetDoNotAllowPads(False); k.SetDoNotAllowFootprints(False); k.SetLayer(lay)
                    o = k.Outline(); o.NewOutline()
                    for xx_, yy_ in ((x1 - 0.05, y1 - 0.05), (x2 + 0.05, y1 - 0.05), (x2 + 0.05, y2 + 0.05), (x1 - 0.05, y2 + 0.05)): o.Append(mm(xx_), mm(yy_))
                    b.Add(k)
                    print("tira solta removida:", lay, i, round(x1, 1), round(y1, 1), round(x2 - x1, 1), round(y2 - y1, 1))
    print("vias de costura:", added)

def drop_dangling_vias(b):
    """Remove vias de sinal ligadas a trilhas em uma so face (nao ligam nada)."""
    near = lambda a, c, d: abs(a.x - c.x) < mm(d) and abs(a.y - c.y) < mm(d)
    pads = [p for f in b.GetFootprints() for p in f.Pads()]
    tr = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_TRACE_T]
    n = 0
    for v in [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_VIA_T]:
        if v.GetNetname() == "/GND":
            continue
        pos = v.GetPosition()
        layers = set()
        for t in tr:
            if t.GetNetname() == v.GetNetname() and (near(t.GetStart(), pos, 0.05) or near(t.GetEnd(), pos, 0.05)):
                layers.add(t.GetLayer())
        for p in pads:
            if p.GetNetname() == v.GetNetname() and p.HitTest(pos):
                if p.GetDrillSize().x > 0: layers |= {pcbnew.F_Cu, pcbnew.B_Cu}
                else: layers.add(pcbnew.F_Cu if p.IsOnLayer(pcbnew.F_Cu) else pcbnew.B_Cu)
        if len(layers) < 2:
            b.RemoveNative(v); n += 1
    print("vias soltas removidas:", n)

def silk(b):
    """Serigrafia (pt-BR): textos do projeto e referencias fora do caminho. Idempotente."""
    for d in list(b.GetDrawings()):
        if d.GetClass() == "PCB_TEXT" and d.GetLayer() in (pcbnew.F_SilkS, pcbnew.B_SilkS):
            b.RemoveNative(d)
    def txt(t, x, y, ang=0, layer=pcbnew.F_SilkS, size=0.9):
        o = pcbnew.PCB_TEXT(b)
        o.SetText(t); o.SetPosition(pcbnew.VECTOR2I(mm(x), mm(y))); o.SetLayer(layer)
        o.SetTextSize(pcbnew.VECTOR2I(mm(size), mm(size))); o.SetTextThickness(mm(0.15)); o.SetTextAngleDegrees(ang)
        o.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_LEFT)
        if layer == pcbnew.B_SilkS: o.SetMirrored(True)
        b.Add(o)
    txt("foxcarts NES v1.0  2026-11-21", 128, 64.9, size=0.8)
    txt("github.com/legendaryredfox/foxcarts", 128, 66.5, size=0.8)
    txt("Hardware CC BY-NC-SA 4.0 | Software PolyForm Noncommercial 1.0.0", 132, 73.0, size=0.8)
    txt("Base: OSCR | medidas: NES-EWROM-01 (TAPR OHL)", 132, 74.5, size=0.8)
    txt("CIC: so U7 OU U8", 157, 69.0, size=0.8)
    txt("ETIQUETA 1-36", 79.8, 124.0, 90, size=0.8)
    txt("TRASEIRO 37-72", 79.8, 112.0, 90, layer=pcbnew.B_SilkS, size=0.8)
    # referencias: CIs no centro do corpo do soquete, capacitores abaixo, jumpers ao lado
    for f in b.GetFootprints():
        r = f.Reference()
        r.SetTextSize(pcbnew.VECTOR2I(mm(0.8), mm(0.8))); r.SetTextThickness(mm(0.12))
        f.Value().SetVisible(False)
        ref = f.GetReference(); pos = f.GetPosition(); x0, y0 = pos.x / 1e6, pos.y / 1e6
        if ref.startswith("U"):
            n = len([p_ for p_ in f.Pads()])
            r.SetPosition(pcbnew.VECTOR2I(mm(x0 + 1.27 * (n // 2 - 1)), mm(y0 - (7.62 if n <= 20 else 15.24) / 2)))
            r.SetTextAngleDegrees(0)
        elif ref.startswith("C"):
            r.SetPosition(pcbnew.VECTOR2I(mm(x0 + 2.5), mm(y0 + 2.5))); r.SetTextAngleDegrees(0)
        elif ref.startswith("JP"):
            r.SetPosition(pcbnew.VECTOR2I(mm(x0 + 0.65), mm(y0 - 2.0))); r.SetTextAngleDegrees(0)
        elif ref == "J1":
            r.SetPosition(pcbnew.VECTOR2I(mm(127), mm(128.2)))

def main():
    b = pcbnew.LoadBoard(PCB)
    for z in b.Zones():
        if z.GetIsRuleArea():
            continue
        z.SetLocalClearance(mm(0.25)); z.SetMinThickness(mm(0.2))
        z.SetThermalReliefGap(mm(0.25)); z.SetThermalReliefSpokeWidth(mm(0.35))
        z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS)  # ilhas de cobre sem ligacao sao removidas
    fps = {f.GetReference(): f for f in b.GetFootprints()}
    for ref, pin in SOLID:
        for pad in fps[ref].Pads():
            if pad.GetNumber() == pin:
                pad.SetLocalZoneConnection(pcbnew.ZONE_CONNECTION_FULL)
    # fingers de GND (pinos 1 e 72): stub de 0,6 mm ate uma via que liga as duas faces
    gnd = b.FindNet("/GND")
    for pad in fps["J1"].Pads():
        if pad.GetNetname() != "/GND":
            continue
        x = pad.GetPosition().x
        front = pad.IsOnLayer(pcbnew.F_Cu)
        layer = pcbnew.F_Cu if front else pcbnew.B_Cu
        px = x + mm(0.625 if front else -0.625)  # mesmo deslocamento dos stubs de sinal (route_nes.py)
        for (x1, y1, x2, y2) in ((x, 129.0, x, 128.7), (x, 128.7, px, 127.6), (px, 127.6, px, 126.2)):
            t = pcbnew.PCB_TRACK(b)
            t.SetStart(pcbnew.VECTOR2I(int(x1) if x1 > 1e5 else mm(x1), mm(y1))); t.SetEnd(pcbnew.VECTOR2I(int(x2) if x2 > 1e5 else mm(x2), mm(y2)))
            t.SetWidth(mm(0.4)); t.SetLayer(layer); t.SetNet(gnd); b.Add(t)
        v = pcbnew.PCB_VIA(b)
        v.SetPosition(pcbnew.VECTOR2I(int(px), mm(126.2))); v.SetWidth(mm(0.6)); v.SetDrill(mm(0.3))
        v.SetViaType(pcbnew.VIATYPE_THROUGH); v.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu); v.SetNet(gnd); b.Add(v)
    drop_dangling_vias(b)
    stitch(b)
    silk(b)
    b.Save(PCB)
    print("ok")

if __name__ == "__main__":
    main()
