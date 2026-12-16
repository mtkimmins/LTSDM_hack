#!/usr/bin/env python3
"""Assign nets and route the LTSDM cartridge PCB (manual 2-layer routing).

Coordinates in mm, origin top-left, x right, y down, fingers at bottom.
U1 centre (5.85, 8.7), C1 centre (12.6, 9.08) vertical.
"""
import sys, shutil
sys.path.append('/usr/lib/kicad/lib/python3/dist-packages')
import pcbnew

PATH = 'ltsdm-cartridge.kicad_pcb'
shutil.copy(PATH, 'ltsdm-cartridge-unrouted-backup.kicad_pcb')
b = pcbnew.LoadBoard(PATH)

# remove any existing tracks/vias (idempotent re-route)
for t in list(b.GetTracks()):
    b.Remove(t)

nets = {}
for name in ('+3V3', 'GND', 'CS', 'SO', 'SCLK', 'SI'):
    n = pcbnew.NETINFO_ITEM(b, name)
    b.Add(n)
    nets[name] = n

pad_nets = {
    'U1': {'1': 'CS', '2': 'SO', '3': '+3V3', '4': 'GND',
           '5': 'SI', '6': 'SCLK', '7': '+3V3', '8': '+3V3'},
    'C1': {'1': '+3V3', '2': 'GND'},
    'J1': {'1': 'SO', '2': 'CS', '3': 'SCLK', '4': 'SI',
           '5': 'GND', '6': 'GND', '7': '+3V3', '8': '+3V3'},
}
for fp in b.GetFootprints():
    ref = fp.GetReference()
    if ref in pad_nets:
        for p in fp.Pads():
            p.SetNet(nets[pad_nets[ref][p.GetPadName()]])

F, B = pcbnew.F_Cu, pcbnew.B_Cu
def V(x, y):
    return pcbnew.VECTOR2I(pcbnew.FromMM(x), pcbnew.FromMM(y))

def track(net, layer, width, points):
    for (x1, y1), (x2, y2) in zip(points, points[1:]):
        t = pcbnew.PCB_TRACK(b)
        t.SetNet(nets[net]); t.SetLayer(layer)
        t.SetWidth(pcbnew.FromMM(width))
        t.SetStart(V(x1, y1)); t.SetEnd(V(x2, y2))
        b.Add(t)

def via(net, x, y):
    v = pcbnew.PCB_VIA(b)
    v.SetNet(nets[net]); v.SetPosition(V(x, y))
    v.SetWidth(pcbnew.FromMM(0.8)); v.SetDrill(pcbnew.FromMM(0.4))
    v.SetLayerPair(F, B)
    b.Add(v)

# SO: U1-2 -> left side -> finger 1
track('SO', F, 0.3, [(3.375, 8.065), (1.85, 8.065), (1.85, 13.5), (3.35, 13.5)])
# CS: U1-1 -> via -> back -> via -> finger 2
track('CS', F, 0.3, [(3.375, 6.795), (1.95, 6.795)])
via('CS', 1.95, 6.795)
track('CS', B, 0.3, [(1.95, 6.795), (1.95, 11.0), (5.89, 11.0)])
via('CS', 5.89, 11.0)
track('CS', F, 0.3, [(5.89, 11.0), (5.89, 13.0)])
# SCLK: U1-6 -> via -> back -> via -> finger 3
track('SCLK', F, 0.3, [(8.325, 9.335), (9.6, 9.5)])
via('SCLK', 9.6, 9.5)
track('SCLK', B, 0.3, [(9.6, 9.5), (9.6, 11.55), (8.43, 11.55)])
via('SCLK', 8.43, 11.55)
track('SCLK', F, 0.3, [(8.43, 11.55), (8.43, 13.0)])
# SI: U1-5 -> finger 4 (front)
track('SI', F, 0.3, [(8.325, 10.605), (10.97, 10.605), (10.97, 13.0)])
# +3V3 front: pin8/pin7 stubs + WP channel under chip to x=10.45 bus
track('+3V3', F, 0.5, [(8.325, 6.795), (10.45, 6.795), (10.45, 8.7)])
track('+3V3', F, 0.5, [(8.325, 8.065), (10.45, 8.065)])
track('+3V3', F, 0.25, [(3.375, 9.335), (4.8, 8.7), (10.45, 8.7)])
via('+3V3', 10.45, 6.795)
# +3V3 back: bus down to back fingers 7/8, branch to capacitor via
track('+3V3', B, 0.5, [(10.45, 6.795), (10.45, 12.45), (8.43, 12.45), (8.43, 13.2)])
track('+3V3', B, 0.5, [(10.97, 12.45), (10.97, 13.2)])
track('+3V3', B, 0.5, [(10.45, 12.45), (12.85, 12.45)])
track('+3V3', B, 0.3, [(12.85, 12.45), (12.85, 10.75), (13.55, 10.75), (13.55, 10.03)])
via('+3V3', 13.55, 10.03)
track('+3V3', F, 0.5, [(12.6, 10.03), (13.55, 10.03)])
# GND: U1-4 -> via -> back fingers 5/6
track('GND', F, 0.5, [(3.375, 10.605), (3.35, 10.605), (3.35, 11.85)])
via('GND', 3.35, 11.85)
track('GND', B, 0.5, [(3.35, 11.85), (3.35, 13.0)])
track('GND', B, 0.5, [(3.35, 12.05), (5.89, 12.05), (5.89, 13.0)])
# GND capacitor: C1-2 -> via -> back around the top -> join GND bus
track('GND', F, 0.5, [(12.6, 8.13), (13.6, 8.13)])
via('GND', 13.6, 8.13)
track('GND', B, 0.5, [(13.6, 8.13), (13.6, 5.5), (6.9, 5.5), (6.9, 12.05), (5.89, 12.05)])

ds = b.GetDesignSettings()
ds.m_CopperEdgeClearance = pcbnew.FromMM(0.2)
# copper well: give the pad an annulus (was pad=drill=0.7)
for fp in b.GetFootprints():
    if fp.GetReference() == '':
        for p in fp.Pads():
            p.SetDrillSize(pcbnew.VECTOR2I(pcbnew.FromMM(0.3), pcbnew.FromMM(0.3)))
# mounting holes have no component body: drop their courtyards
for fp in b.GetFootprints():
    if fp.GetReference() in ('H_LARGE', 'H_SMALL'):
        for g in list(fp.GraphicalItems()):
            if g.GetLayer() in (pcbnew.F_CrtYd, pcbnew.B_CrtYd):
                fp.Remove(g)
# remove duplicate board-level U1 text (footprint reference already shows)
for d in list(b.GetDrawings()):
    if d.GetClass() == 'PCB_TEXT' and d.GetText() == 'U1':
        b.Remove(d)
b.BuildConnectivity()
conn = b.GetConnectivity()
print('unconnected items:', conn.GetUnconnectedCount(True) if hasattr(conn, 'GetUnconnectedCount') else '?')
b.Save(PATH)
print('saved routed board')
