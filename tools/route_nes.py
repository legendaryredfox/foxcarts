#!/usr/bin/env python3
"""Roteamento do NES em duas etapas (o Freerouting 2.4 falha com NullPointerException quando o DSN traz fiacao
pre-existente e faz fan-out com vias nos 72 fingers SMD).

Uso (python do sistema, com pcbnew):
    /usr/bin/python3 tools/route_nes.py prep    # cria route_tmp.kicad_pcb (sem J1; pontos de teste no lugar dos fingers) e route_tmp.dsn
    java -jar ~/.kicad-mcp/freerouting.jar -de route_tmp.dsn -do route_tmp.ses -mp 20
    /usr/bin/python3 tools/route_nes.py merge   # importa o .ses, copia trilhas/vias para a placa real e liga cada finger ao seu ponto
Os arquivos temporarios ficam em $ROUTE_TMP (padrao: nes/hardware-v1.0/.route_tmp/, ignorado pelo git). A rede /GND so e roteada com ROUTE_GND=1 (por padrao fica para as zonas).
"""
import os, shutil, sys
import pcbnew

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from boards import CFG, PCB, ROOT, BOARD, single_pad_nets  # noqa: E402
TMP = os.environ.get("ROUTE_TMP", os.path.join(ROOT, BOARD, "hardware-v1.0", ".route_tmp"))
TPCB = os.path.join(TMP, "route_tmp.kicad_pcb")
DSN = os.path.join(TMP, "route_tmp.dsn")
SES = os.path.join(TMP, "route_tmp.ses")
mm = pcbnew.FromMM
DY = CFG["dy"]
TP_Y = 127.6 + DY  # y dos pontos de saida dos fingers (acima do topo dos pads, y=128,5; a aba comeca em y=127)

def finger_points(b):
    j1 = {f.GetReference(): f for f in b.GetFootprints()}["J1"]
    out = []
    lone = single_pad_nets(b)
    for pad in j1.Pads():
        net = pad.GetNet().GetNetname()
        if not net or net.startswith("unconnected") or net == "/GND" or net in lone:
            continue
        front = pad.IsOnLayer(pcbnew.F_Cu)
        # o pino n (frente) e o n+36 (traseira) ficam no mesmo x: separar os pontos de saida em +-0,625 mm
        out.append((pad.GetNumber(), net, pad.GetPosition().x, front, pad.GetPosition().x + mm(0.625 if front else -0.625)))
    return out

def prep():
    os.makedirs(TMP, exist_ok=True)
    shutil.copy(PCB, TPCB)
    b = pcbnew.LoadBoard(TPCB)
    pts = finger_points(b)
    fps = {f.GetReference(): f for f in b.GetFootprints()}
    b.RemoveNative(fps["J1"])
    for t in list(b.GetTracks()): b.RemoveNative(t)
    for z in list(b.Zones()):
        if not z.GetIsRuleArea(): b.RemoveNative(z)
    # GND fora do roteamento: zonas
    for fp in b.GetFootprints():
        for pad in fp.Pads():
            if pad.GetNet().GetNetname() == "/GND" and not os.environ.get("ROUTE_GND"):
                pad.SetNetCode(0)
    # o roteador nao pode usar a faixa y>=126 (stubs dos fingers); nas duas faces
    for layer in (pcbnew.F_Cu, pcbnew.B_Cu):
        z = pcbnew.ZONE(b)
        z.SetIsRuleArea(True); z.SetZoneName("faixa_stubs")
        z.SetDoNotAllowTracks(True); z.SetDoNotAllowVias(True); z.SetDoNotAllowZoneFills(False)
        z.SetDoNotAllowPads(False); z.SetDoNotAllowFootprints(False)
        z.SetLayer(layer)
        o = z.Outline(); o.NewOutline()
        sx0, sx1 = CFG["strip_x"]; sy = CFG["strip_ymax"]
        for xx, yy in ((sx0, 128.1 + DY), (sx1, 128.1 + DY), (sx1, sy), (sx0, sy)): o.Append(mm(xx), mm(yy))
        b.Add(z)
    if CFG.get("gnd_keepout"):  # reserva o caminho do stub e da via de GND dos fingers (finish_nes.py) para o roteador nao passar rente
        gdx = CFG.get("gnd_dx", 0.625); vy = CFG.get("gnd_vy", 126.2) + DY
        for pad in fps["J1"].Pads():
            if pad.GetNetname() != "/GND":
                continue
            front = pad.IsOnLayer(pcbnew.F_Cu)
            px_ = pad.GetPosition().x / 1e6 + (gdx if front else -gdx)
            for layer in (pcbnew.F_Cu, pcbnew.B_Cu):
                z = pcbnew.ZONE(b)
                z.SetIsRuleArea(True); z.SetZoneName("reserva_gnd_dedo_%s_%d" % (pad.GetNumber(), layer))
                z.SetDoNotAllowTracks(True); z.SetDoNotAllowVias(True); z.SetDoNotAllowZoneFills(False)
                z.SetDoNotAllowPads(False); z.SetDoNotAllowFootprints(False); z.SetLayer(layer)
                o = z.Outline(); o.NewOutline()
                for xx, yy in ((px_ - 1.1, vy - 1.1), (px_ + 1.1, vy - 1.1), (px_ + 1.1, 128.1 + DY), (px_ - 1.1, 128.1 + DY)): o.Append(mm(xx), mm(yy))
                b.Add(z)
    for num, net, xpad, front, x in pts:
        fp = pcbnew.FOOTPRINT(b)
        fp.SetReference("TP" + num); fp.SetPosition(pcbnew.VECTOR2I(x, mm(TP_Y)))
        pad = pcbnew.PAD(fp)
        pad.SetNumber("1"); pad.SetAttribute(pcbnew.PAD_ATTRIB_PTH); pad.SetShape(pcbnew.PAD_SHAPE_CIRCLE)
        pad.SetSize(pcbnew.VECTOR2I(mm(0.8), mm(0.8))); pad.SetDrillSize(pcbnew.VECTOR2I(mm(0.4), mm(0.4)))
        pad.SetLayerSet(pad.PTHMask()); pad.SetPosition(pcbnew.VECTOR2I(x, mm(TP_Y)))
        pad.SetNet(b.FindNet(net))
        fp.Add(pad); b.Add(fp)
    b.Save(TPCB)
    ok = pcbnew.ExportSpecctraDSN(b, DSN)
    # +5V roteada com 0,3 mm (alargar depois onde couber); a classe Power do projeto pede 0,6 mm e trava o roteador
    t = open(DSN, encoding="utf-8").read()
    t = t.replace("(width 600)", "(width 300)")
    open(DSN, "w", encoding="utf-8").write(t)
    print("pontos:", len(pts), "DSN:", ok)

def merge():
    t = pcbnew.LoadBoard(TPCB)
    if not list(t.GetTracks()):
        # O ImportSpecctraSES do Python do pcbnew devolve False com este .ses; o MCP do KiCad (import_ses) importa e salva
        # a placa temporaria. Tente o Python e, se falhar, importe com o MCP e rode o merge de novo.
        if not pcbnew.ImportSpecctraSES(t, SES):
            raise SystemExit("importe o .ses na placa temporaria com o MCP (import_ses) e rode o merge de novo")
    b = pcbnew.LoadBoard(PCB)
    for tr in list(b.GetTracks()): b.RemoveNative(tr)
    nets = {n: b.FindNet(n) for n in set(tt.GetNetname() for tt in t.GetTracks())}
    nt = nv = 0
    for tr in t.GetTracks():
        net = b.FindNet(tr.GetNetname())
        if tr.Type() == pcbnew.PCB_VIA_T:
            v = pcbnew.PCB_VIA(b)
            v.SetPosition(tr.GetPosition()); v.SetWidth(tr.GetWidth(pcbnew.F_Cu)); v.SetDrill(tr.GetDrillValue())
            v.SetViaType(tr.GetViaType()); v.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu); v.SetNet(net)
            b.Add(v); nv += 1
        elif tr.Type() == pcbnew.PCB_TRACE_T:
            n = pcbnew.PCB_TRACK(b)
            n.SetStart(tr.GetStart()); n.SetEnd(tr.GetEnd()); n.SetWidth(tr.GetWidth()); n.SetLayer(tr.GetLayer()); n.SetNet(net)
            b.Add(n); nt += 1
        else:
            print("tipo nao tratado:", tr.Type())
    # fingers: trilha do pad ate o ponto + via no ponto (liga as duas faces, qualquer que seja a face da chegada)
    j1 = {f.GetReference(): f for f in b.GetFootprints()}["J1"]
    lone = single_pad_nets(b)
    for pad in j1.Pads():
        net = pad.GetNet()
        name = net.GetNetname()
        if not name or name.startswith("unconnected") or name in lone:
            continue
        pos = pad.GetPosition()
        layer = pcbnew.F_Cu if pad.IsOnLayer(pcbnew.F_Cu) else pcbnew.B_Cu
        if name == "/GND":
            pad.SetLocalZoneConnection(pcbnew.ZONE_CONNECTION_FULL)
            continue
        w = 0.6 if name == "/+5V" else 0.2
        front = layer == pcbnew.F_Cu
        px = pos.x + mm(0.625 if front else -0.625)
        for (x1, y1, x2, y2) in ((pos.x, mm(129.5 + DY), pos.x, mm(128.7 + DY)), (pos.x, mm(128.7 + DY), px, mm(TP_Y))):
            s_ = pcbnew.PCB_TRACK(b)
            s_.SetStart(pcbnew.VECTOR2I(x1, y1)); s_.SetEnd(pcbnew.VECTOR2I(x2, y2))
            s_.SetWidth(mm(w)); s_.SetLayer(layer); s_.SetNet(net); b.Add(s_)
        other = pcbnew.B_Cu if front else pcbnew.F_Cu
        near = lambda p: abs(p.x - px) < mm(0.05) and abs(p.y - mm(TP_Y)) < mm(0.05)
        arrives_other = any(tr.GetLayer() == other and (near(tr.GetStart()) or near(tr.GetEnd()))
                            for tr in b.GetTracks() if tr.Type() == pcbnew.PCB_TRACE_T and tr.GetNetname() == name)
        arrives_same = any(tr.GetLayer() == layer and (near(tr.GetStart()) or near(tr.GetEnd()))
                           for tr in b.GetTracks() if tr.Type() == pcbnew.PCB_TRACE_T and tr.GetNetname() == name and tr.GetWidth() != mm(w) or False)
        if True:  # via sempre; drop_dangling_vias (finish) remove as que ficarem em uma face so
            v = pcbnew.PCB_VIA(b)
            v.SetPosition(pcbnew.VECTOR2I(px, mm(TP_Y))); v.SetWidth(mm(0.6)); v.SetDrill(mm(0.3))
            v.SetViaType(pcbnew.VIATYPE_THROUGH); v.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu); v.SetNet(net); b.Add(v)
    b.Save(PCB)
    print("copiadas:", nt, "trilhas,", nv, "vias")

if __name__ == "__main__":
    {"prep": prep, "merge": merge}[sys.argv[1]]()
