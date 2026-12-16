# LTSDM cartridge PCB — KiCad project, v0.1

Built 2026-12-08 in KiCad 7.0.11, from the LTSDM_hack repo. Open
`ltsdm-cartridge.kicad_pro` in KiCad 7 or newer.

**Status (2026-12-14): schematic verified (netlist checked). PCB is routed,
DRC 0 unconnected / no clearance errors, assuming the v3 1:1 overlay is
correct — Mike prints it 2026-12-15 to confirm chip/capacitor placement.
Gerbers exported and zipped (`ltsdm-cartridge-gerbers-v0.1.zip`, form
settings in `fab-order-spec.md`), but do not order until that print
confirms placement and Mike gives the go-ahead.**

## Files
- `ltsdm-cartridge.kicad_sch` — schematic (also as `ltsdm-cartridge-schematic.pdf`)
- `ltsdm-cartridge.kicad_pcb` — PCB starter, 2-layer, board thickness 1.6 mm (decided 2026-12-09; official board measured 1.4 mm)
- `ltsdm-cartridge.net` — netlist exported from the schematic
- `ltsdm-cartridge.pretty/EDGE8_2.54mm.kicad_mod` — gold-finger footprint
- `fp-lib-table` — points KiCad at that footprint library

## Schematic — netlist (verified by `kicad-cli sch export netlist`)

Sources, in order of authority:
1. LTSDM_hack wiki, **26-May-2025** — Mike's own continuity check:
   front fingers L→R `SO, /CS, SCLK, SI`; back fingers L→R
   `GND, GND, WP/HOLD/VCC, WP/HOLD/VCC`; HOLD and WP tied to VCC.
2. LTSDM_hack wiki, **30-May-2025** — same, in table form:
   CS = /CS front middle-left, SI front far-right, SO front far-left,
   SCLK front middle-right, GND back far-left, VCC/HOLD/WP back far-right.
3. `docs/physical_specs.md` — C15 measured 20 µF desoldered, 2.2 × 1.3 mm (0805). Design value updated to **22 µF** 2026-12-15 (standard nominal; 20 µF is within ±20% of 22 µF). Schematic/PCB/netlist updated; schematic PDF export is stale until next KiCad session. Gerbers unaffected (value text is on F.Fab, not exported).
4. P25D80SH datasheet (PUYA, Jan 2022) — pinout
   1 CS#, 2 SO, 3 WP#, 4 GND, 5 SI, 6 SCLK, 7 HOLD#, 8 VCC; 2.3–3.6 V.

| Net | U1 P25D80SH | J1 gold fingers | C1 |
|---|---|---|---|
| +3V3 | 8 VCC, 3 WP#, 7 HOLD# | 7 VCC, 8 VCC | 1 |
| GND | 4 GND | 5 GND, 6 GND | 2 |
| /CS | 1 CS# | 2 /CS | — |
| SO (MISO) | 2 SO | 1 SO | — |
| SI (MOSI) | 5 SI | 4 SI | — |
| SCLK | 6 SCLK | 3 SCLK | — |

Notes:
- WP# and HOLD# are tied to VCC **on-board**, exactly as the official
  board does. That disables write protection / hold, i.e. the chip is
  write-permissible and the projector only sends read commands.
- Connect **both** VCC fingers and **both** GND fingers. Mike's wiki
  16-Jun-2025 note: dumps were garbage until both VCC/HOLD/WP fingers
  were powered.
- 3.3 V only. 5 V will damage the P25D80SH. (The 2k/3k resistor dividers
  in the flasher README are for the Arduino flasher only — they are NOT
  parts on this cartridge PCB.)

## Thickness — the question Mike asked

**No, thickness is not in the schematic, and you do not make it there.**

- The schematic (`.kicad_sch`) contains no board thickness at all.
  It only says which pins connect to which.
- Thickness lives in the **PCB file**: PCB Editor → File → Board Setup →
  Board Stackup → Board thickness. This project is set to **1.6 mm**,
  decided 2026-12-09 by Mike. The official board measured 1.4 mm in
  `docs/physical_specs.md`, but 1.4 mm is non-standard (see below),
  the PATIKIL / projector card-edge sockets are designed for 1.6 mm
  nominal, and Mike observed that the projector's sockets look
  identical to the PATIKIL socket on his flasher shield — so 1.6 mm
  is the thickness to order. Verified: the PCB file's
  `(general (thickness 1.6))` was set and read back.
- Thickness is asked for **again, externally, on the fab order form**:
  PCBWay / JLCPCB → board thickness → **1.6 mm**. That is where you
  tell the fab what to actually make. Too thick = won't insert; too
  thin = socket springs won't make contact.
  Checked 2026-12-09: 1.4 mm is not a standard thickness at any of
  the usual prototype fabs, not just PCBWay. JLCPCB lists
  0.4/0.6/0.8/1.0/1.2/1.6/2.0 mm; PCBWay lists
  0.2/0.4/0.6/0.8/1.0/1.2/1.6/2.0/2.4/2.6/2.8/3.0/3.2 mm;
  NextPCB lists 0.6/0.8/1.0/1.2/1.6/2.0/2.5/3.0/3.2 mm;
  OSH Park only does 1.6 mm (and 0.8 mm); Eurocircuits pools
  1.00/1.55/2.40 mm. For a 2-layer board the thickness is the stock
  laminate core, so 1.4 mm is a special-order laminate anywhere.
  Any full-service fab can still build it as a custom / non-pooling
  order — ask sales for a quote, it is not a dropdown pick, and
  expect extra cost and lead time. Note the tolerance overlap:
  nominal 1.6 mm ±10% is 1.44–1.76 mm, and a nominal 1.55 mm board
  can be 1.4–1.7 mm, so the official board's measured 1.4 mm may
  well be a nominal 1.55/1.6 mm board at the low end of tolerance
  (plus the caliper's ±0.2 mm). Decided 2026-12-09: order **1.6 mm**,
  standard everywhere, and test-fit in the projector socket.
  Note on the PATIKIL 8-pin card-edge socket John-K found
  (Amazon.ca B0BPP6SVRD, used on Mike's Arduino flasher shield):
  a card-edge connector does specify a mating-board thickness, but
  only as a range, not an exact value — typical 2.54 mm-pitch
  card-edge sockets are designed for 1.6 mm nominal, accepting
  roughly 1.37–1.78 mm — so the range includes both 1.4 and 1.6 mm
  and cannot distinguish them. The PATIKIL listing also gives no
  datasheet or thickness spec (Amazon blocks AI-agent access to
  the page, checked 2026-12-09). And that socket is the flasher's,
  not the projector's: it proves 1.4 mm fits the flasher, not that
  1.4 mm is the design thickness. The projector's own socket is
  the one that matters, and its spec is unknown — test-fit there.
  Minimum order at PCBWay is 5 boards. Gold fingers are a Yes/No
  option on the order form, with bevelling at 20° / 30° / 45°, and
  the finish to pick is "Immersion gold + gold fingers with hard
  gold" (gold-finger plating per their capabilities page: nickel
  120–150 µin, gold 30–50 µin).

## PCB starter — what it has, what it does not

Has:
- Edge.Cuts outline: top 14.5 mm wide × 11.1 mm, bottom 12.1 mm × 8.8 mm,
  centred step, total height 19.9 mm. Bottom corners are a 2 mm radius
  (re-measured by Mike 2026-12-11; previously a 2 mm chamfer placeholder).
- Mounting holes: small Ø2.0 mm at (2.6, 3.2), large Ø4.0 mm at
  (10.7, 3.0), centres calculated from the edge margins in
  `physical_specs.md` assuming the margins are edge-to-edge.
- U1 footprint `Package_SO:SOIC-8_3.9x4.9mm_P1.27mm` at (5.85, 8.7),
  C1 `C_0805_2012Metric` at (12.6, 9.08) rotated 90° (vertical, beside
  the chip at the bottom-right of the top section). Moved 2026-12-14
  after Mike's 1:1 overlay: outline, both holes, copper well and
  fingers were perfect; chip moved left/down (centre x from right outer edge 10.4mm minus half the 9.1mm pad tip-to-tip; y from 13.5mm bottom-to-chip-top), capacitor
  moved from (9.5, 3.8) where it overlapped the large hole.
  Pad style decided 2026-12-14: keep compact standard SOIC-8 pads (6.9mm tip-to-tip) centred on the chip body, rather than custom long pads matching the official 9.1mm span, Mike confirmed 2026-12-14 in person: no holes on the back, pins jut out of the chip and bend like feet to touch the pads underneath — surface-mount gull-wing, settled. Positions are now overlay-guided, still to be re-checked with the
  v2 overlay sheet (`ltsdm-1to1-overlay.pdf`, now drawing chip pads).
- J1 gold fingers: 8 pads, 1.5 × 7.4 mm, 2.54 mm pitch, centres
  x = 3.35, 5.89, 8.43, 10.97, y centre 16.2 (fingers run 12.5–19.9).
  Front pads 1–4 on F.Cu, back pads 5–8 on B.Cu, no solder paste,
  mask open. That X placement is checked against the spec margins:
  left margin 1.4 mm, right margin 1.6 mm — it reproduces both.
- Copper well: Ø0.7 mm at (5.6, 1.5), no net assigned.

Routing (done 2026-12-14, assuming v3 overlay correct; Mike prints
it 2026-12-15 to confirm):
- Nets assigned in the PCB (+3V3, GND, CS, SO, SCLK, SI) and all
  routed 2-layer by `route_board.py` (manual routing, re-runnable
  from `ltsdm-cartridge-unrouted-backup.kicad_pcb`).
- DRC (`drc-report.txt`): 0 unconnected pads, no clearance errors.
  Remaining 16 violations are 8 gold-finger pads flush to the board
  edge (intentional for an edge connector) and 8 warnings
  (footprint-library config, silkscreen clipping).
- Render: `ltsdm-cartridge-routed.png`; KiCad exports
  `ltsdm-cartridge-routed.pdf` / `.svg`.
- Copper well pad given a 0.3mm drill (was pad=drill=0.7, no annulus);
  purpose/net still unknown, no net assigned.

Does NOT have:
- A fab order yet. Gerbers/drill files exported 2026-12-14
  (`gerbers/`, zipped as `ltsdm-cartridge-gerbers-v0.1.zip`); they go
  stale if the v3 overlay print moves a footprint.
- A verified chip/cap position (v3 print pending) or a verified
  copper-well purpose.
  (Corner radius now measured ~2 mm, chip body measured 4.6 × 3.5 mm,
  both 2026-12-11 — see below.)

## Still to verify before ordering (do not skip)

1. **1:1 print test.** Plot the PCB PDF at 100%, lay the official board
   on top. Outline, holes, and finger positions must overlay exactly.
2. **Chip body width — measured 2026-12-11: 4.6 mm long × 3.5 mm wide.**
   P25D80SH comes in SOP-8 150 mil and 208 mil. The footprint here is
   the 150 mil (3.9 mm body) one, and the measurement supports it:
   3.5 mm wide is far from the 208 mil 5.28 mm body and close to the
   150 mil 3.9 mm body (a little under, as expected if the calipers
   sat on the bevelled top face; length 4.6 vs 4.9 mm typ likewise).
   No footprint swap needed. A pin tip-to-tip span reading (~6.0 mm
   for 150 mil, ~7.9 mm for 208 mil) would close it out completely.
   Datasheet numbers (PUYA P25D80SH §13, Jan 2022) to compare against:
   150 mil — body width E1 3.8–4.0 mm (typ 3.9), body length D 4.8–5.0
   (typ 4.9), pin tip-to-tip E 5.8–6.2 (typ 6.0), pitch 1.27 mm,
   body height A max 1.75 mm; 208 mil — E1 5.18–5.38 (typ 5.28),
   D 5.13–5.33, E 7.8–8.0, pitch 1.27, height A max 2.15 mm.
   The datasheet alone cannot settle it — the chip is sold in both —
   so the body-width measurement is still the decisive check
   (~3.9 mm = 150 mil, ~5.3 mm = 208 mil). But the height already
   leans 150 mil: the measured total thickness is 2.9 mm (board
   bottom to chip top), i.e. the chip stands ~1.5 mm above the
   1.4 mm board, which matches the 150 mil body height and is well
   under the ~1.9 mm a 208 mil body would stand. Two independent
   measurements pointing the same way — still confirm with the
   body-width reading before routing.
3. **Chip / cap X/Y.** U1 and C1 positions are estimated from the
   front photo. Measure pad centres from a datum corner and correct
   them in the PCB before routing.
4. **Bottom corner radius — re-measured 2026-12-11: ~2 mm.**
   `physical_specs.md` previously said "Rounded corners of Bottom =
   7.0 mm", taken with the caliper depth rod; that cannot be a radius
   on a 12.1 mm-wide end (max 6.05 mm) and is now corrected in the
   spec doc. The PCB outline now uses 2 mm radius arcs at both bottom
   corners, replacing the 2 mm chamfer placeholder. Confirm on the
   1:1 print overlay.
   How: calipers cannot measure a radius directly, and the depth rod
   (the thin bar that slides out of the end) is a linear depth gauge,
   not a radius probe — it measures a straight distance, so a reading
   taken against a curve is a chord / setback, not the radius.
   Easiest reliable ways: (a) a radius-gauge leaf set — press leaves
   against the corner until one sits flush with no gap; (b) trace the
   board on paper, extend the two straight edges until they meet at
   the imaginary sharp corner, and measure from that intersection to
   where the curve leaves the straight edge — that distance is the
   radius, and it should agree on both edges; (c) print the PCB PDF
   at 1:1 with candidate radii (1.5, 2, 2.5, 3 mm) and overlay the
   official board. Radius is low-stakes here: a slightly smaller
   radius that stays inside the official outline will still fit.
5. **Hole-centre interpretation.** Margins were assumed edge-to-edge.
   Confirm the hole centres against the photo.
6. **Copper well.** Purpose unknown — via? test point? Leave
   unconnected until its continuity is checked on the official board.
7. **Bevel / hard gold.** At order time: ENIG + hard gold fingers
   30 µin minimum, bevel ~30° on the finger edge, electrical test.
   See `../ltsdm-pcb-design-brief.md` for the full fab spec.

## How to use this in KiCad

1. Open `ltsdm-cartridge.kicad_pro`.
2. Schematic: check the netlist above against the drawing.
3. PCB: Tools → Update PCB from Schematic, then route the 6 nets.
   Keep SCLK / SI / SO short. WP# and HOLD# are short stubs to VCC.
4. File → Plot → Gerbers + drill files, check in a Gerber viewer,
   print 1:1, then order.
