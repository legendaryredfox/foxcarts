#!/usr/bin/env python3
"""Roteador A* (grade de 0,1 mm, 45 graus, duas faces) para fechar ligacoes que o Freerouting deixou abertas.

Uso (python do sistema, com pcbnew e numpy):
    /usr/bin/python3 tools/route_astar.py <placa.kicad_pcb> <rede> <x_ini> <y_ini> <F|B> <ref_destino> <pino_destino> [largura_mm]
Roteia da posicao inicial (na face indicada) ate o pad de destino, desviando de todo cobre de outras redes (folga 0,2 mm),
de keepouts e da borda (0,5 mm). Grava as trilhas e vias na propria placa. Zonas de cobre sao ignoradas (o preenchimento se adapta).
"""
import heapq
import math
import sys

import numpy as np
import pcbnew

mm = pcbnew.FromMM
R = 0.1  # mm por celula


def main():
    path, net, x0, y0, face, ref, pin = sys.argv[1:8]
    w = float(sys.argv[8]) if len(sys.argv) > 8 else 0.2
    x0, y0 = float(x0), float(y0)
    b = pcbnew.LoadBoard(path)
    bb = b.GetBoardEdgesBoundingBox()
    X0, Y0 = bb.GetX() / 1e6 - 2, bb.GetY() / 1e6 - 2
    W = int((bb.GetWidth() / 1e6 + 4) / R) + 1
    H = int((bb.GetHeight() / 1e6 + 4) / R) + 1
    cl = 0.2

    def cell(x, y):
        return int(round((x - X0) / R)), int(round((y - Y0) / R))

    def stamp(arr, x, y, rad):
        cx, cy = cell(x, y)
        r = int(math.ceil(rad / R))
        x1, x2, y1, y2 = max(cx - r, 0), min(cx + r + 1, W), max(cy - r, 0), min(cy + r + 1, H)
        gx, gy = np.ogrid[x1:x2, y1:y2]
        arr[x1:x2, y1:y2] |= ((gx - cx) ** 2 + (gy - cy) ** 2) <= (r * r)

    def stamp_rect(arr, xa, ya, xb, yb, infl):
        x1, y1 = cell(xa - infl, ya - infl)
        x2, y2 = cell(xb + infl, yb + infl)
        arr[max(x1, 0):min(x2 + 1, W), max(y1, 0):min(y2 + 1, H)] = True

    def stamp_seg(arr, xa, ya, xb, yb, rad):
        n = max(int(math.hypot(xb - xa, yb - ya) / (R / 2)), 1)
        for i in range(n + 1):
            stamp(arr, xa + (xb - xa) * i / n, ya + (yb - ya) * i / n, rad)

    trk = [np.zeros((W, H), bool), np.zeros((W, H), bool)]  # celulas proibidas para o centro de uma trilha
    via = [np.zeros((W, H), bool), np.zeros((W, H), bool)]  # idem para o centro de uma via
    L = {pcbnew.F_Cu: 0, pcbnew.B_Cu: 1}
    for t in b.GetTracks():
        if t.GetNetname() == net:
            continue
        if t.Type() == pcbnew.PCB_VIA_T:
            p = t.GetPosition()
            r = t.GetWidth(pcbnew.F_Cu) / 2e6
            for k in (0, 1):
                stamp(trk[k], p.x / 1e6, p.y / 1e6, r + cl + w / 2)
                stamp(via[k], p.x / 1e6, p.y / 1e6, r + cl + 0.3)
        else:
            l = L.get(t.GetLayer())
            if l is None:
                continue
            a, e = t.GetStart(), t.GetEnd()
            r = t.GetWidth() / 2e6
            stamp_seg(trk[l], a.x / 1e6, a.y / 1e6, e.x / 1e6, e.y / 1e6, r + cl + w / 2)
            stamp_seg(via[l], a.x / 1e6, a.y / 1e6, e.x / 1e6, e.y / 1e6, r + cl + 0.3)
    goal = None
    for fp in b.GetFootprints():
        for pad in fp.Pads():
            p = pad.GetPosition()
            if fp.GetReference() == ref and pad.GetNumber() == pin:
                goal = (p.x / 1e6, p.y / 1e6)
            if pad.GetNetname() == net:
                continue
            bx = pad.GetBoundingBox()
            xa, ya = bx.GetX() / 1e6, bx.GetY() / 1e6
            xb, yb = xa + bx.GetWidth() / 1e6, ya + bx.GetHeight() / 1e6
            for k, lay in ((0, pcbnew.F_Cu), (1, pcbnew.B_Cu)):
                if pad.IsOnLayer(lay):
                    stamp_rect(trk[k], xa, ya, xb, yb, cl + w / 2)
                    stamp_rect(via[k], xa, ya, xb, yb, cl + 0.3)
    assert goal, "destino nao achado"
    for z in b.Zones():
        if z.GetIsRuleArea() and z.GetDoNotAllowTracks():
            bx = z.GetBoundingBox()
            xa, ya = bx.GetX() / 1e6, bx.GetY() / 1e6
            xb, yb = xa + bx.GetWidth() / 1e6, ya + bx.GetHeight() / 1e6
            for k, lay in ((0, pcbnew.F_Cu), (1, pcbnew.B_Cu)):
                if z.IsOnLayer(lay):
                    stamp_rect(trk[k], xa, ya, xb, yb, 0)
                    stamp_rect(via[k], xa, ya, xb, yb, 0)
    # borda: fora do contorno ou a menos de 0,5 mm
    outline = []
    for d in b.GetDrawings():
        if d.GetLayer() == pcbnew.Edge_Cuts and d.GetShape() == pcbnew.SHAPE_T_SEGMENT:
            a, e = d.GetStart(), d.GetEnd()
            outline.append((a.x / 1e6, a.y / 1e6, e.x / 1e6, e.y / 1e6))
    edge = np.zeros((W, H), bool)
    for xa, ya, xb, yb in outline:
        stamp_seg(edge, xa, ya, xb, yb, 0.7 + w / 2)
    gx, gy = np.meshgrid(np.arange(W) * R + X0, np.arange(H) * R + Y0, indexing="ij")
    inside = np.zeros((W, H), bool)
    for xa, ya, xb, yb in outline:  # ray casting (+x)
        cond = ((ya > gy) != (yb > gy)) & (gx < (xb - xa) * (gy - ya) / (yb - ya + 1e-12) + xa)
        inside ^= cond
    for k in (0, 1):
        trk[k] |= edge | ~inside
        via[k] |= edge | ~inside
    sl = 0 if face == "F" else 1
    start = cell(x0, y0)
    g = cell(*goal)
    # as vizinhancas da celula inicial e do destino ficam livres para trilha (conectam ao proprio cobre)
    r = int(0.6 / R)
    for k in (0, 1):
        for c in (start, g):
            trk[k][c[0] - r:c[0] + r + 1, c[1] - r:c[1] + r + 1] = False
    dirs = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)]
    pq = [(0.0, 0.0, start[0], start[1], sl)]
    came = {}
    best = {(start[0], start[1], sl): 0.0}
    found = None
    while pq:
        f, gc, x, y, l = heapq.heappop(pq)
        if (x, y) == g:
            found = (x, y, l)
            break
        if gc > best.get((x, y, l), 1e18) + 1e-9:
            continue
        prev = came.get((x, y, l))
        for dx, dy in dirs:
            nx, ny = x + dx, y + dy
            if not (0 <= nx < W and 0 <= ny < H) or trk[l][nx, ny]:
                continue
            turn = 0.3 if (prev is not None and (prev[3], prev[4]) != (dx, dy)) else 0.0
            c = gc + (1.414 if dx and dy else 1.0) + turn
            if c < best.get((nx, ny, l), 1e18):
                best[(nx, ny, l)] = c
                came[(nx, ny, l)] = (x, y, l, dx, dy)
                heapq.heappush(pq, (c + math.hypot(nx - g[0], ny - g[1]), c, nx, ny, l))
        o = 1 - l
        if not via[l][x, y] and not via[o][x, y] and not trk[o][x, y]:
            c = gc + 15
            if c < best.get((x, y, o), 1e18):
                best[(x, y, o)] = c
                came[(x, y, o)] = (x, y, l, 0, 0)
                heapq.heappush(pq, (c + math.hypot(x - g[0], y - g[1]), c, x, y, o))
    if not found:
        xs = [k[0] for k in best]; ys = [k[1] for k in best]
        print("SEM CAMINHO; celulas alcancadas:", len(best), "x", X0 + min(xs) * R, X0 + max(xs) * R, "y", Y0 + min(ys) * R, Y0 + max(ys) * R,
              "camadas", sorted(set(k[2] for k in best)))
        sys.exit(2)
    pts = [found]
    while pts[-1] in came:
        x, y, l, dx, dy = came[pts[-1]]
        pts.append((x, y, l))
    pts.reverse()
    netobj = b.FindNet(net)

    def pos(c):
        return pcbnew.VECTOR2I(mm(X0 + c[0] * R), mm(Y0 + c[1] * R))

    nseg = nvia = 0
    i = 0
    while i < len(pts) - 1:
        if pts[i + 1][2] != pts[i][2]:  # troca de camada: via
            v = pcbnew.PCB_VIA(b)
            v.SetPosition(pos(pts[i]))
            v.SetWidth(mm(0.6))
            v.SetDrill(mm(0.3))
            v.SetViaType(pcbnew.VIATYPE_THROUGH)
            v.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu)
            v.SetNet(netobj)
            b.Add(v)
            nvia += 1
            i += 1
            continue
        d = (pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1])
        j = i + 1
        while j + 1 < len(pts) and pts[j + 1][2] == pts[i][2] and (pts[j + 1][0] - pts[j][0], pts[j + 1][1] - pts[j][1]) == d:
            j += 1
        t = pcbnew.PCB_TRACK(b)
        t.SetStart(pos(pts[i]))
        t.SetEnd(pos(pts[j]))
        t.SetWidth(mm(w))
        t.SetLayer(pcbnew.F_Cu if pts[i][2] == 0 else pcbnew.B_Cu)
        t.SetNet(netobj)
        b.Add(t)
        nseg += 1
        i = j
    b.Save(path)
    print(f"ok: {nseg} trilhas, {nvia} vias")


if __name__ == "__main__":
    main()
