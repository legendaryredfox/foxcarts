#!/usr/bin/env python3
"""Acabamento do layout NES depois do roteamento (nao apaga trilhas): ajusta as zonas de GND e liga pads de GND
isolados a zona com conexao solida. Rodar com /usr/bin/python3. Idempotente."""
import os
import pcbnew

import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from boards import CFG, PCB, BOARD  # noqa: E402
mm = pcbnew.FromMM
DY = CFG["dy"]
SOLID = CFG["solid"]  # pads de GND sem ligacao termica suficiente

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

def connect_islands(b):
    """Une os pedacos de GND em um so grupo (via/pad furado liga a face F e a B): pares de pedacos sem pad nem ligacao ao grupo principal ganham uma via de ponte."""
    pcbnew.ZONE_FILLER(b).Fill(b.Zones())
    gnd = b.FindNet("/GND")
    frags = []
    for z in b.Zones():
        if z.GetIsRuleArea() or z.GetNetname() != "/GND":
            continue
        for lay in (pcbnew.F_Cu, pcbnew.B_Cu):
            if z.IsOnLayer(lay):
                polys = z.GetFilledPolysList(lay)
                for i in range(polys.OutlineCount()):
                    frags.append((lay, i, polys))
    par = list(range(len(frags)))
    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]; a = par[a]
        return a
    def at(lay, pos):
        for k, (l, i, pl) in enumerate(frags):
            if l == lay and pl.Contains(pos, i):
                return k
        return None
    def link(pos):
        a, c = at(pcbnew.F_Cu, pos), at(pcbnew.B_Cu, pos)
        if a is not None and c is not None:
            par[find(a)] = find(c)
    for t in b.GetTracks():
        if t.Type() == pcbnew.PCB_VIA_T and t.GetNetname() == "/GND":
            link(t.GetPosition())
    for f in b.GetFootprints():
        for p_ in f.Pads():
            if p_.GetNetname() == "/GND" and p_.GetDrillSize().x > 0:
                link(p_.GetPosition())
    pads = [(p.GetPosition().x, p.GetPosition().y) for f in b.GetFootprints() for p in f.Pads() if p.GetDrillSize().x > 0]
    vias = lambda: [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_VIA_T]
    near = lambda a, c, d: (a[0] - c[0]) ** 2 + (a[1] - c[1]) ** 2 < (mm(d)) ** 2
    main = find(max(range(len(frags)), key=lambda k: frags[k][2].Outline(frags[k][1]).BBox().GetWidth() * frags[k][2].Outline(frags[k][1]).BBox().GetHeight()))
    added = 0
    for _ in range(40):
        roots = {find(k) for k in range(len(frags))}
        if roots == {find(main)}:
            break
        progress = False
        for k, (lay, i, pl) in enumerate(frags):
            if find(k) == find(main):
                continue
            other = pcbnew.B_Cu if lay == pcbnew.F_Cu else pcbnew.F_Cu
            bb = pl.Outline(i).BBox()
            x1, y1 = bb.GetX() / 1e6, bb.GetY() / 1e6
            x2, y2 = x1 + bb.GetWidth() / 1e6, y1 + bb.GetHeight() / 1e6
            done = False
            for rr, dp, dv in ((0.45, 1.4, 1.0), (0.35, 1.1, 0.8), (0.3, 0.9, 0.7)):
                yy = y1
                while yy <= y2 and not done:
                    xx = x1
                    while xx <= x2 and not done:
                        pt = pcbnew.VECTOR2I(mm(xx), mm(yy))
                        if pl.Contains(pt, i):
                            m = at(other, pt)
                            ok = m is not None and find(m) == find(main)
                            ring = all(pl.Contains(pcbnew.VECTOR2I(mm(xx + dx), mm(yy + dy)), i) and at(other, pcbnew.VECTOR2I(mm(xx + dx), mm(yy + dy))) == m
                                       for dx, dy in ((0, 0), (rr, 0), (-rr, 0), (0, rr), (0, -rr))) if ok else False
                            xy = (mm(xx), mm(yy))
                            if ring and not any(near(xy, q, dp) for q in pads) and not any(
                                    near(xy, (o.GetPosition().x, o.GetPosition().y), dv) for o in vias()):
                                v = pcbnew.PCB_VIA(b)
                                v.SetPosition(pt); v.SetWidth(mm(0.6)); v.SetDrill(mm(0.3))
                                v.SetViaType(pcbnew.VIATYPE_THROUGH); v.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu); v.SetNet(gnd)
                                b.Add(v); added += 1; done = True
                                par[find(k)] = find(m)
                        xx += 0.25
                    yy += 0.25
                if done:
                    progress = True
                    break
        if not progress:
            break
    left = len({find(k) for k in range(len(frags))}) - 1
    print("pontes de GND:", added, "| grupos de GND fora do principal:", left)
    for k, (lay, i, pl) in enumerate(frags):
        if find(k) != find(main):
            bb = pl.Outline(i).BBox()
            print("  pedaco fora do grupo principal:", "F" if lay == pcbnew.F_Cu else "B", round(bb.GetX() / 1e6, 1), round(bb.GetY() / 1e6, 1), round(bb.GetWidth() / 1e6, 1), round(bb.GetHeight() / 1e6, 1))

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
    for t_, x_, y_, a_, f_, sz_ in CFG["silk"]:
        txt(t_, x_, y_, a_, pcbnew.F_SilkS if f_ == "F" else pcbnew.B_SilkS, sz_)
    # referencias: CIs no centro do corpo do soquete, capacitores abaixo, jumpers ao lado
    for f in b.GetFootprints():
        r = f.Reference()
        r.SetTextSize(pcbnew.VECTOR2I(mm(0.8), mm(0.8))); r.SetTextThickness(mm(0.12))
        f.Value().SetVisible(False)
        ref = f.GetReference(); pos = f.GetPosition(); x0, y0 = pos.x / 1e6, pos.y / 1e6
        if ref == "U1" and str(f.GetFPID().GetLibItemName()).startswith("PLCC"):
            r.SetPosition(pcbnew.VECTOR2I(mm(x0 - 1.27), mm(y0 + 5.0))); r.SetTextAngleDegrees(0)
        elif ref.startswith("U"):
            n = len([p_ for p_ in f.Pads()])
            r.SetPosition(pcbnew.VECTOR2I(mm(x0 + 1.27 * (n // 2 - 1)), mm(y0 - (7.62 if n <= 20 else 15.24) / 2)))
            r.SetTextAngleDegrees(0)
        elif ref.startswith("C"):
            r.SetPosition(pcbnew.VECTOR2I(mm(x0 + 2.5), mm(y0 + (-2.5 if ref in CFG.get("ref_above", []) else 2.5)))); r.SetTextAngleDegrees(0)
        elif ref.startswith("JP"):
            r.SetPosition(pcbnew.VECTOR2I(mm(x0 + 0.65), mm(y0 - 2.0))); r.SetTextAngleDegrees(0)
        elif ref == "J1":
            r.SetPosition(pcbnew.VECTOR2I(mm(CFG["ref_j1"][0]), mm(CFG["ref_j1"][1])))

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
        def seg_dist(pt, a, c):
            ax, ay, cx, cy = a.x, a.y, c.x, c.y
            dx, dy = cx - ax, cy - ay
            L2 = dx * dx + dy * dy
            t_ = 0 if L2 == 0 else max(0, min(1, ((pt[0] - ax) * dx + (pt[1] - ay) * dy) / L2))
            return ((pt[0] - (ax + t_ * dx)) ** 2 + (pt[1] - (ay + t_ * dy)) ** 2) ** 0.5
        def clear_spot(pxx, vyy):
            """via de GND (0,6) e stub: folga >= 0,25 mm de trilha/via/pad de outra rede"""
            for t_ in b.GetTracks():
                if t_.GetNetname() == "/GND":
                    continue
                if t_.Type() == pcbnew.PCB_VIA_T:
                    c = t_.GetPosition()
                    if ((pxx - c.x) ** 2 + (mm(vyy) - c.y) ** 2) ** 0.5 < mm(0.3 + t_.GetWidth(pcbnew.F_Cu) / 2e6 + 0.25):
                        return False
                else:
                    for yy in (vyy, vyy + 0.8, vyy + 1.6):
                        if seg_dist((pxx, mm(yy)), t_.GetStart(), t_.GetEnd()) < mm(0.3 + t_.GetWidth() / 2e6 + 0.25):
                            return False
            return True
        vy0 = CFG.get("gnd_vy", 126.2) + DY
        px, vy = None, vy0
        for gdx in (CFG.get("gnd_dx", 0.625), 0.9, 1.1, 0.35, 0.0):
            for dv in (0.0, -0.6, -1.2, -1.8):
                cand = x + mm(gdx if front else -gdx)
                if clear_spot(cand, vy0 + dv):
                    px, vy = cand, vy0 + dv
                    break
            if px is not None:
                break
        if px is None:
            print("AVISO: sem lugar livre para a via de GND do finger; usando o padrao")
            px = x + mm(CFG.get("gnd_dx", 0.625) if front else -CFG.get("gnd_dx", 0.625))
        for (x1, y1, x2, y2) in ((x, 129.0 + DY, x, 128.7 + DY), (x, 128.7 + DY, px, 127.6 + DY), (px, 127.6 + DY, px, vy)):
            t = pcbnew.PCB_TRACK(b)
            t.SetStart(pcbnew.VECTOR2I(int(x1) if x1 > 1e5 else mm(x1), mm(y1))); t.SetEnd(pcbnew.VECTOR2I(int(x2) if x2 > 1e5 else mm(x2), mm(y2)))
            t.SetWidth(mm(0.4)); t.SetLayer(layer); t.SetNet(gnd); b.Add(t)
        v = pcbnew.PCB_VIA(b)
        v.SetPosition(pcbnew.VECTOR2I(int(px), mm(vy))); v.SetWidth(mm(0.6)); v.SetDrill(mm(0.3))
        v.SetViaType(pcbnew.VIATYPE_THROUGH); v.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu); v.SetNet(gnd); b.Add(v)
    drop_dangling_vias(b)
    stitch(b)
    connect_islands(b)
    silk(b)
    b.Save(PCB)
    print("ok")

if __name__ == "__main__":
    main()
