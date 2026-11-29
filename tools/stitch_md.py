#!/usr/bin/env python3
"""Costura de GND do Mega Drive (depois de route_md.py merge): poe vias de GND (0,6/0,3) em grade de 2,54 mm onde as duas
zonas de GND (F.Cu e B.Cu) existem e nada de outra rede esta perto, depois reenche as zonas. Idempotente (vias de GND ja
existentes contam). Rodar com /usr/bin/python3."""
import os, math
import pcbnew

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PCB = os.path.join(ROOT, "megadrive", "hardware-v1.0", "foxcart.kicad_pcb")
mm = pcbnew.FromMM


def main():
    b = pcbnew.LoadBoard(PCB)
    gnd = b.FindNet("/GND")
    padpos = [(p.GetPosition().x / 1e6, p.GetPosition().y / 1e6) for f in b.GetFootprints() for p in f.Pads() if p.GetDrillSize().x > 0]
    for t in list(b.GetTracks()):  # via de GND colada em furo de pad (rodada anterior): remove
        if t.Type() == pcbnew.PCB_VIA_T and t.GetNetname() == "/GND" and any(math.hypot(t.GetPosition().x / 1e6 - px, t.GetPosition().y / 1e6 - py) < 1.0 for px, py in padpos):
            b.RemoveNative(t)
    for z in b.Zones():  # ilhas de cobre sem ligacao somem no preenchimento
        if not z.GetIsRuleArea(): z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS)
    pcbnew.ZONE_FILLER(b).Fill(b.Zones())
    zs = {}
    for z in b.Zones():
        if z.GetIsRuleArea() or z.GetNetname() != "/GND": continue
        for lay in (pcbnew.F_Cu, pcbnew.B_Cu):
            if z.IsOnLayer(lay): zs[lay] = z
    polys = {lay: zs[lay].GetFilledPolysList(lay) for lay in zs}
    ring = [(0, 0)] + [(0.8 * math.cos(a * math.pi / 4), 0.8 * math.sin(a * math.pi / 4)) for a in range(8)]
    items = []  # (x, y, raio, rede) em mm
    for f in b.GetFootprints():
        for p in f.Pads():
            r = max(p.GetSize().x, p.GetSize().y) / 2e6
            items.append((p.GetPosition().x / 1e6, p.GetPosition().y / 1e6, r, p.GetNetname()))
    segs = []
    for t in b.GetTracks():
        if t.Type() == pcbnew.PCB_VIA_T:
            items.append((t.GetPosition().x / 1e6, t.GetPosition().y / 1e6, t.GetWidth(pcbnew.F_Cu) / 2e6, t.GetNetname()))
        else:
            segs.append((t.GetStart().x / 1e6, t.GetStart().y / 1e6, t.GetEnd().x / 1e6, t.GetEnd().y / 1e6, t.GetWidth() / 2e6, t.GetNetname()))

    def dseg(px, py, s):
        x1, y1, x2, y2 = s[:4]
        dx, dy = x2 - x1, y2 - y1
        L = dx * dx + dy * dy
        t = 0 if L == 0 else max(0, min(1, ((px - x1) * dx + (py - y1) * dy) / L))
        return math.hypot(px - (x1 + t * dx), py - (y1 + t * dy))

    def free(x, y):
        for ix, iy, r, n in items:
            if n != "/GND" and math.hypot(x - ix, y - iy) < r + 0.3 + 0.35 + 0.1: return False
            if n == "/GND" and math.hypot(x - ix, y - iy) < 1.6: return False
        for s in segs:
            if s[5] != "/GND" and dseg(x, y, s) < s[4] + 0.3 + 0.35 + 0.1: return False
        return True

    def covered(x, y):
        return all(polys[lay].Contains(pcbnew.VECTOR2I(mm(x + dx), mm(y + dy))) for lay in polys for dx, dy in ring)

    add = 0
    y = 52.0
    while y < 100.0:
        x = 102.0
        while x < 182.0:
            if covered(x, y) and free(x, y):
                v = pcbnew.PCB_VIA(b); v.SetPosition(pcbnew.VECTOR2I(mm(x), mm(y)))
                v.SetWidth(mm(0.6)); v.SetDrill(mm(0.3)); v.SetNet(gnd); b.Add(v)
                items.append((x, y, 0.3, "/GND")); add += 1
            x += 2.54
        y += 2.54
    pcbnew.ZONE_FILLER(b).Fill(b.Zones())
    # segunda passada: ilhas de zona sem via de GND (grade fina, raio menor); uma via por ilha
    ring2 = [(0, 0)] + [(0.5 * math.cos(a * math.pi / 4), 0.5 * math.sin(a * math.pi / 4)) for a in range(8)]
    polys = {lay: zs[lay].GetFilledPolysList(lay) for lay in zs}
    def free2(x, y):
        if any(math.hypot(x - px, y - py) < 1.0 for px, py in padpos): return False
        for ix, iy, r, n in items:
            if n != "/GND" and math.hypot(x - ix, y - iy) < r + 0.3 + 0.2 + 0.05: return False
        for sg in segs:
            if sg[5] != "/GND" and dseg(x, y, sg) < sg[4] + 0.3 + 0.2 + 0.02: return False
        return True
    for lay in (pcbnew.F_Cu, pcbnew.B_Cu):
        pl = polys[lay]
        for i in range(pl.OutlineCount()):
            if any(t.Type() == pcbnew.PCB_VIA_T and t.GetNetname() == "/GND" and pl.Contains(t.GetPosition(), i) for t in b.GetTracks()):
                continue
            bb = pl.Outline(i).BBox()
            x1, y1 = bb.GetX() / 1e6, bb.GetY() / 1e6
            x2, y2 = x1 + bb.GetWidth() / 1e6, y1 + bb.GetHeight() / 1e6
            done = False
            yy = y1
            while yy <= y2 and not done:
                xx = x1
                while xx <= x2 and not done:
                    if pl.Contains(pcbnew.VECTOR2I(mm(xx), mm(yy)), i) and all(polys[l].Contains(pcbnew.VECTOR2I(mm(xx + dx), mm(yy + dy))) for l in polys for dx, dy in ring2) and free2(xx, yy):
                        v = pcbnew.PCB_VIA(b); v.SetPosition(pcbnew.VECTOR2I(mm(xx), mm(yy)))
                        v.SetWidth(mm(0.6)); v.SetDrill(mm(0.3)); v.SetNet(gnd); b.Add(v)
                        items.append((xx, yy, 0.3, "/GND")); add += 1; done = True
                    xx += 0.4
                yy += 0.4
    pcbnew.ZONE_FILLER(b).Fill(b.Zones())
    ring2 = [(0, 0)] + [(0.35 * math.cos(a * math.pi / 4), 0.35 * math.sin(a * math.pi / 4)) for a in range(8)]
    # terceira passada: componentes de GND (ilhas ligadas por via/pad) que nao chegam a ilha principal
    for _ in range(6):
        polys = {lay: zs[lay].GetFilledPolysList(lay) for lay in zs}
        nodes = [(lay, i) for lay in polys for i in range(polys[lay].OutlineCount())]
        par = {n: n for n in nodes}
        def find(n):
            while par[n] != n:
                par[n] = par[par[n]]; n = par[n]
            return n
        conn = [t.GetPosition() for t in b.GetTracks() if t.Type() == pcbnew.PCB_VIA_T and t.GetNetname() == "/GND"]
        conn += [p_.GetPosition() for f in b.GetFootprints() for p_ in f.Pads() if p_.GetNetname() == "/GND" and p_.GetDrillSize().x > 0]
        for pos in conn:
            hit = [n for n in nodes if polys[n[0]].Contains(pos, n[1])]
            for h in hit[1:]: par[find(h)] = find(hit[0])
        main = max(nodes, key=lambda n: polys[n[0]].Outline(n[1]).BBox().GetWidth() * polys[n[0]].Outline(n[1]).BBox().GetHeight())
        bad = [n for n in nodes if find(n) != find(main)]
        if not bad: break
        placed = False
        for lay, i in bad:
            other = pcbnew.B_Cu if lay == pcbnew.F_Cu else pcbnew.F_Cu
            oi = [j for (l2, j) in nodes if l2 == other and find((l2, j)) == find(main)]
            bb = polys[lay].Outline(i).BBox()
            x1, y1 = bb.GetX() / 1e6, bb.GetY() / 1e6
            x2, y2 = x1 + bb.GetWidth() / 1e6, y1 + bb.GetHeight() / 1e6
            yy = y1
            while yy <= y2 and not placed:
                xx = x1
                while xx <= x2 and not placed:
                    P = lambda dx, dy: pcbnew.VECTOR2I(mm(xx + dx), mm(yy + dy))
                    if all(polys[lay].Contains(P(dx, dy), i) for dx, dy in ring2) and all(any(polys[other].Contains(P(dx, dy), j) for j in oi) for dx, dy in ring2) and free2(xx, yy):
                        v = pcbnew.PCB_VIA(b); v.SetPosition(P(0, 0))
                        v.SetWidth(mm(0.6)); v.SetDrill(mm(0.3)); v.SetNet(gnd); b.Add(v)
                        items.append((xx, yy, 0.3, "/GND")); add += 1; placed = True
                    xx += 0.4
                yy += 0.4
            if placed: break
        if not placed: print("sem ponto para", bad); break
        pcbnew.ZONE_FILLER(b).Fill(b.Zones())
    pcbnew.ZONE_FILLER(b).Fill(b.Zones())
    b.Save(PCB)
    print("vias de GND adicionadas:", add)


if __name__ == "__main__":
    main()
