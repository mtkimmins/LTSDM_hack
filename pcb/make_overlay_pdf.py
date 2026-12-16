#!/usr/bin/env python3
"""Generate a true 1:1 print overlay PDF for the LTSDM cartridge PCB.

Board geometry (mm, origin top-left, x right, y down, fingers at bottom):
outline top 14.5 wide x 11.1 tall, bottom section 12.1 wide (x 1.2..13.3),
total height 19.9, bottom corners 2mm radius arcs.
"""
import math

S = 72.0 / 25.4  # pt per mm
PAGE_W, PAGE_H = 612.0, 792.0  # US Letter

cmds = []

def pt(x_mm, y_mm, ox, oy_top, scale=1.0, mirror=False):
    x = (14.5 - x_mm) if mirror else x_mm
    return (ox + x * scale * S, oy_top - y_mm * scale * S)

def line(x1, y1, x2, y2, ox, oy, scale=1.0, mirror=False):
    a = pt(x1, y1, ox, oy, scale, mirror); b = pt(x2, y2, ox, oy, scale, mirror)
    cmds.append(f"{a[0]:.2f} {a[1]:.2f} m {b[0]:.2f} {b[1]:.2f} l S")

def rect(x, y, w, h, ox, oy, scale=1.0, mirror=False, fill=False):
    # x,y = top-left in board coords
    a = pt(x, y, ox, oy, scale, mirror)
    x0 = a[0] - (w * scale * S if mirror else 0)
    cmds.append(f"{x0:.2f} {a[1] - h*scale*S:.2f} {w*scale*S:.2f} {h*scale*S:.2f} re {'f' if fill else 'S'}")

def circle(cx, cy, r, ox, oy, scale=1.0, mirror=False):
    k = 0.5522847498 * r
    pts = []
    for (x, y) in [(cx+r, cy), (cx, cy+r), (cx-r, cy), (cx, cy-r)]:
        pts.append(pt(x, y, ox, oy, scale, mirror))
    # bezier circle, board y down -> pdf y up handled by pt()
    c = []
    for (x, y) in [(cx+r, cy+k), (cx+k, cy+r), (cx-k, cy+r), (cx-r, cy+k),
                   (cx-r, cy-k), (cx-k, cy-r), (cx+k, cy-r), (cx+r, cy-k)]:
        c.append(pt(x, y, ox, oy, scale, mirror))
    cmds.append(f"{pts[0][0]:.2f} {pts[0][1]:.2f} m")
    for i in range(4):
        c1, c2, e = c[2*i], c[2*i+1], pts[(i+1) % 4]
        cmds.append(f"{c1[0]:.2f} {c1[1]:.2f} {c2[0]:.2f} {c2[1]:.2f} {e[0]:.2f} {e[1]:.2f} c")
    cmds.append("S")

def arc_corner(cx, cy, r, start_deg, ox, oy, scale=1.0, mirror=False):
    # quarter arc approximated by one cubic bezier; angles in board coords (y down)
    k = 0.5522847498 * r
    a0 = math.radians(start_deg); a1 = math.radians(start_deg + 90)
    p0 = (cx + r*math.cos(a0), cy + r*math.sin(a0))
    p3 = (cx + r*math.cos(a1), cy + r*math.sin(a1))
    # tangent directions (direction of travel, increasing angle, y down)
    t0 = (-math.sin(a0), math.cos(a0)); t1 = (-math.sin(a1), math.cos(a1))
    p1 = (p0[0] + k*t0[0], p0[1] + k*t0[1])
    p2 = (p3[0] - k*t1[0], p3[1] - k*t1[1])
    P = [pt(x, y, ox, oy, scale, mirror) for (x, y) in (p0, p1, p2, p3)]
    cmds.append(f"{P[0][0]:.2f} {P[0][1]:.2f} m {P[1][0]:.2f} {P[1][1]:.2f} "
                f"{P[2][0]:.2f} {P[2][1]:.2f} {P[3][0]:.2f} {P[3][1]:.2f} c S")

def text(x_pt, y_pt, s, size=10):
    esc = s.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
    cmds.append(f"0 0 0 rg BT /F1 {size} Tf {x_pt:.1f} {y_pt:.1f} Td ({esc}) Tj ET")

def draw_board(ox, oy_top, scale=1.0, mirror=False, label=""):
    cmds.append("0.7 w 0 0 0 RG")
    # outline
    line(0, 0, 14.5, 0, ox, oy_top, scale, mirror)
    line(14.5, 0, 14.5, 11.1, ox, oy_top, scale, mirror)
    line(14.5, 11.1, 13.3, 11.1, ox, oy_top, scale, mirror)
    line(13.3, 11.1, 13.3, 17.9, ox, oy_top, scale, mirror)
    line(1.2, 11.1, 0, 11.1, ox, oy_top, scale, mirror)
    line(0, 11.1, 0, 0, ox, oy_top, scale, mirror)
    line(1.2, 17.9, 1.2, 11.1, ox, oy_top, scale, mirror)
    line(11.3, 19.9, 3.2, 19.9, ox, oy_top, scale, mirror)
    # bottom corners, r=2: left centre (3.2,17.9) from angle 180 to 90 going
    # clockwise in board coords is decreasing angle; use start 90 -> 180 CCW in
    # math coords with y down gives the SW quadrant. Draw both via arc_corner
    # with appropriate start angles:
    arc_corner(3.2, 17.9, 2.0, 90, ox, oy_top, scale, mirror)    # (3.2,19.9)->(1.2,17.9)
    arc_corner(11.3, 17.9, 2.0, 0, ox, oy_top, scale, mirror)    # (13.3,17.9)->(11.3,19.9)
    # holes + copper well
    circle(2.6, 3.2, 1.0, ox, oy_top, scale, mirror)
    circle(10.7, 3.0, 2.0, ox, oy_top, scale, mirror)
    circle(5.6, 1.5, 0.35, ox, oy_top, scale, mirror)
    # gold fingers
    cmds.append("0.85 0.65 0 rg 0.85 0.65 0 RG")
    for cx in (3.35, 5.89, 8.43, 10.97):
        rect(cx - 0.75, 12.5, 1.5, 7.4, ox, oy_top, scale, mirror, fill=True)
    cmds.append("0 0 0 RG")
    # chip pads (actual pins): SOIC-8 pads 1.95 x 0.6 at x centre +/-2.475,
    # y centre -1.905/-0.635/+0.635/+1.905; centre (5.85,8.7): right outer edge 10.4, pad tip-to-tip 9.1
    cmds.append("0.6 0.6 0.6 rg")
    for dx in (-2.475, 2.475):
        for dy in (-1.905, -0.635, 0.635, 1.905):
            rect(5.85 + dx - 0.975, 8.7 + dy - 0.3, 1.95, 0.6, ox, oy_top, scale, mirror, fill=True)
    cmds.append("0 0 0 RG")
    # chip body (measured 4.6 long x 3.5 wide, long axis vertical)
    rect(5.85 - 1.75, 8.7 - 2.3, 3.5, 4.6, ox, oy_top, scale, mirror)
    # capacitor 2.2 long x 1.3 wide, vertical, centre (12.6,9.08) beside chip,
    # pads 1.45 x 1.0 at y centre +/-0.95 (2026-12-14 overlay)
    cmds.append("0.6 0.6 0.6 rg")
    for dy in (-0.95, 0.95):
        rect(12.6 - 0.725, 9.08 + dy - 0.5, 1.45, 1.0, ox, oy_top, scale, mirror, fill=True)
    cmds.append("0 0 0 RG")
    rect(12.6 - 0.65, 9.08 - 1.1, 1.3, 2.2, ox, oy_top, scale, mirror)
    # official pad outlines measured 2026-12-14: chip pad tip span x1.3..10.4,
    # cap pads x12.0..13.2, y7.1..8.7 and y9.6..10.9 (dashed effect via thin grey)
    cmds.append("0.35 w 0.4 0.4 0.4 RG")
    rect(1.3, 8.7 - 2.205, 9.1, 4.41, ox, oy_top, scale, mirror)
    rect(12.0, 7.1, 1.2, 1.6, ox, oy_top, scale, mirror)
    rect(12.0, 9.6, 1.2, 1.3, ox, oy_top, scale, mirror)
    cmds.append("0.7 w 0 0 0 RG")
    if label:
        text(ox, oy_top + 14, label, 10)

# --- page layout (pt) ---
text(54, 752, "LTSDM cartridge PCB - 1:1 print overlay", 15)
text(54, 734, "Print at 100% / Actual size. Turn OFF 'Fit to page' / 'Shrink to fit'.", 10)
text(54, 720, "Check the ruler below with calipers first: 0 to 50 must measure 50.0 mm.", 10)
text(54, 706, "If it does not, fix printer scaling before judging the board outline.", 10)

# calibration ruler 0..50mm at y=680
cmds.append("0.7 w 0 0 0 RG")
x_r, y_r = 54, 680
cmds.append(f"{x_r} {y_r} m {x_r + 50*S:.2f} {y_r} l S")
for mm in range(0, 51, 5):
    h = 12 if mm % 10 == 0 else 7
    cmds.append(f"{x_r + mm*S:.2f} {y_r} m {x_r + mm*S:.2f} {y_r + h} l S")
    if mm % 10 == 0:
        text(x_r + mm*S - 4, y_r - 14, str(mm), 8)
text(x_r + 52*S, y_r - 3, "mm", 9)

# 1:1 front and back, side by side, board top at y=640
draw_board(90, 640, 1.0, mirror=False, label="FRONT 1:1 (chip side, fingers down)")
draw_board(310, 640, 1.0, mirror=True, label="BACK 1:1 (mirrored, as seen from back)")
text(90, 640 - 19.9*S - 18, "Top width 14.5 mm, total height 19.9 mm,", 8)
text(90, 640 - 19.9*S - 29, "bottom width 12.1 mm, corner radius 2 mm.", 8)
text(310, 640 - 19.9*S - 18, "Lay official board on the print, align", 8)
text(310, 640 - 19.9*S - 29, "fingers + holes, check outline follows.", 8)

# enlarged reference (NOT 1:1)
draw_board(90, 500, 3.0, mirror=False, label="FRONT 3x enlarged - reference only, NOT 1:1")
text(90 + 14.5*3*S + 18, 500 - 10, "Gold fingers (gold), holes, copper well,", 9)
text(90 + 14.5*3*S + 18, 500 - 24, "chip body 4.6 x 3.5 mm and capacitor", 9)
text(90 + 14.5*3*S + 18, 500 - 38, "positions are photo-estimated - the", 9)
text(90 + 14.5*3*S + 18, 500 - 52, "overlay checks outline, holes and", 9)
text(90 + 14.5*3*S + 18, 500 - 66, "finger position, not chip placement.", 9)

text(54, 300, "How to use:", 11)
steps = [
    "1. Print this page at 100% (Actual size), no fit/shrink.",
    "2. Measure the ruler: 0-50 must be 50.0 mm on paper. Reprint with",
    "   corrected scaling if not (e.g. printed 49 mm -> print at 102%).",
    "3. Cut out the FRONT 1:1 outline, or print on transparency film.",
    "4. Lay the official PCB on top, chip side up, fingers down.",
    "   Align the gold fingers and the two holes first.",
    "5. Check: outline edges, the step at 11.1 mm, bottom width and",
    "   the 2 mm corner curves all follow the official board.",
    "6. Repeat with the BACK view, board flipped over.",
    "7. Note any mismatch in mm and direction (e.g. 'left edge 0.5 mm",
    "   proud at the step') - that is the correction to make in KiCad.",
]
for i, s in enumerate(steps):
    text(54, 284 - i*14, s, 9.5)

content = "\n".join(cmds).encode()
objs = []
objs.append(b"<< /Type /Catalog /Pages 2 0 R >>")
objs.append(b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>")
objs.append(f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {PAGE_W} {PAGE_H}] "
            f"/Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>".encode())
objs.append(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>")
objs.append(b"<< /Length " + str(len(content)).encode() + b" >>\nstream\n" + content + b"\nendstream")

out = bytearray(b"%PDF-1.4\n")
offsets = []
for i, o in enumerate(objs, 1):
    offsets.append(len(out))
    out += f"{i} 0 obj\n".encode() + o + b"\nendobj\n"
xref = len(out)
out += f"xref\n0 {len(objs)+1}\n0000000000 65535 f \n".encode()
for off in offsets:
    out += f"{off:010d} 00000 n \n".encode()
out += f"trailer\n<< /Size {len(objs)+1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode()

path = "ltsdm-1to1-overlay.pdf"
with open(path, "wb") as f:
    f.write(out)
print(path, len(out), "bytes; ruler 50mm =", 50*S, "pt; board top width 14.5mm =", 14.5*S, "pt")
