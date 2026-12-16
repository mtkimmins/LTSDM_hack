# LTSDM cartridge PCB v0.1 — fab order spec (prepared 2026-12-14)

**Gate before ordering: Mike's v3 1:1 overlay print (planned 2026-12-15)
must confirm chip/capacitor placement. If it shows a shift, the Gerbers
below are stale — move the footprint, re-run `route_board.py`, re-export.**
No order has been placed and none should be without Mike's go-ahead.

## Upload file
- `ltsdm-cartridge-gerbers-v0.1.zip` — 9 Gerber layers (F/B copper, paste,
  silkscreen, mask, Edge.Cuts) + Excellon drill files split PTH/NPTH,
  exported from KiCad 7.0.11 on 2026-12-14. Loose files in `gerbers/`.

## PCBWay form settings
- Board type: single PCB, 2 layers
- Dimensions: 14.5 × 19.9 mm (stepped outline in Edge.Cuts; the job file
  reports 14.6 × 20.0 including outline line width)
- Quantity: 5 (minimum) — Mike to confirm
- Thickness: **1.6 mm** (decided 2026-12-09; official board measured
  1.4 mm, projector/flasher sockets are 1.6 mm nominal)
- Material: FR-4, TG150 or standard
- Surface finish: **Immersion gold + gold fingers with hard gold**
  (hard gold 30 µin minimum on the fingers)
- Gold fingers: **Yes**, bevel **30°**
- Solder mask / silkscreen: green / white to match official (Mike's call)
- Via process: tented or untented — no preference; vias are 0.4 mm drill
- Electrical test: flying probe
- Assembly: none (bare boards; U1 P25D80SH SOIC-8 and C1 22 µF 0805
  hand-soldered)

## Drill summary (from the exported files)
- NPTH: Ø2.0 mm at (2.6, 3.2), Ø4.0 mm at (10.7, 3.0) — mounting holes,
  verified perfect on the 1:1 overlay
- PTH: 0.4 mm vias + one 0.3 mm hole at (5.6, 1.5) — the copper well,
  purpose/net still unknown, carries no net

## DRC at export
0 unconnected pads, no clearance errors. 14 paper violations, all
accounted for: 8 gold-finger pads flush to the board edge (intentional
for an edge connector) + 6 footprint-library config warnings.
Silkscreen clipping fixed 2026-12-15 by hiding the H_SMALL and J1
reference labels; Gerbers re-exported the same day. See `drc-report.txt`.

## PCBWay quote (2026-12-15, quote only, nothing ordered)
- Gerber zip uploaded; PCBWay detected 2-layer 14.5 × 19.9 mm.
- Settings as above: FR-4 TG150, 1.6mm, 1oz Cu, green/white, edge
  connector yes, hard gold 30 µin / Ni 120 µin, immersion gold 1 µin,
  bevel 30°, tenting vias, bare boards. No flying-probe selector on
  the quote form; no separate charge shown.
- Fabrication: **$48.82 USD for qty 5 and the same $48.82 for qty 10**
  (base board was $5.00 before edge-connector/hard-gold selections,
  so ~$43.82 is the hard-gold process premium; 30 µin vs 10 µin and
  bevelling did not change the price).
- Build time 5–6 days, estimated shipment 2026-12-21.
- Shipping to Canada: Global Direct $4.66 (7–9 business days, est.
  delivery 2026-12-29) → total $53.48 USD qty 5 / $53.54 qty 10.
  DHL $26.55 (2–4 business days). Duties/VAT not included; final
  price subject to PCBWay review.

## Other fabricator quotes (2026-12-15, quote only, nothing ordered)
- **JLCPCB**: qty 5 $37.41 / qty 10 $38.88 USD + $1.50 promo shipping
  to Canada (8–12 business days), 3-day production. ENIG gold fingers
  only 1–2 µin, no hard gold; bevel disabled for boards <50×50mm.
- **NextPCB**: true 30 µin hard gold + bevel needs engineer quote
  (no instant price); 5 µin hard gold + bevel $99.00 qty 5 or 10
  + $6.33 shipping, 7-day build. Standard ENIG 1 µin + bevel (no
  angle choice): qty 10 $36.83 list / $16.83 first-order + $6.33
  shipping, 72h build.
- **OSH Park**: 3 boards $2.20 / 12 boards $8.80 USD, free slow
  untracked shipping to Canada, purple mask, ENIG only, no hard
  gold fingers, no bevel. Ships in 9–12 calendar days.
- PCBWay remains the only instant quote with true 30 µin hard gold
  + 30° bevel: $53.54 USD total for 10 delivered (Global Direct).

## Order placed (2026-12-15)
Mike chose **OSH Park**: 12 boards, order **Bi4NRWWY**, $8.80 USD
paid, free Standard First Class Mail to Canada, status awaiting
panelization. Purple mask, ENIG, no hard gold, no bevel.
https://oshpark.com/orders/Bi4NRWWY
