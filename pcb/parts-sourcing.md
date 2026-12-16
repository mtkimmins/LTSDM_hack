# LTSDM cartridge PCB v0.1 — parts sourcing (checked 2026-12-15)

Bare boards need two parts each: U1 flash + C1 decoupling capacitor.
Nothing ordered. Prices/stock as shown on the live pages at check time.

## Preferred: exact chip from LCSC

- **U1: PUYA P25D80SH-SSH-IT** (LCSC C7419754) — exact official chip,
  SOP-8 150 mil (datasheet §13.1: body 3.9 mm typ × 4.8–5.0 mm),
  8 Mbit, 2.3–3.6 V.
  https://www.lcsc.com/product-detail/C7419754.html
  - In stock: **180 only**, ships now. Minimum 5, multiples of 5.
  - USD $0.2599 ea at qty 10 (5+ tier); 50+ is $0.206.
  - 10 pcs = $2.60; 15 pcs (5 spares for soldering losses) = $3.90.
- **C1: CCTC TCC0805X5R226M100FT** (LCSC C380338) — 22 µF X5R ±20%,
  10 V, 0805. https://www.lcsc.com/product-detail/C380338.html
  - In stock: 242,820. Minimum/multiple 10. USD $0.1009 ea at qty 10
    ($1.01 for 10).
  - No 20 µF 0805 ceramic found on LCSC. 22 µF is the standard nominal
    value; the official capacitor measured 20 µF desoldered, which is
    within ±20% of 22 µF, so the official part was very likely a
    nominal 22 µF. Decoupling value is not critical either way.

LCSC Canada shipping cost/options were not shown without sign-in/address,
so landed cost is unverified — shipping will likely exceed the ~$3.61
parts total for 10 boards' worth.

## Backup: DigiKey Canada (substitute chip, pinout unverified)

DigiKey does not list the PUYA part. Closest in-stock 8 Mbit SPI NOR in
8-SOIC 150 mil (3.90 mm), 2.7–3.6 V:

- Gigadevice GD25Q80ETIGR — Active, 17,858 in stock, CAD $1.25 ea at
  qty 10. https://www.digikey.ca/en/products/detail/gigadevice-electronics-singapore-pte-ltd/GD25Q80ETIGR/14113861
- Capacitor: KYOCERA AVX 0805ZD226MAT2A — 22 µF 10 V X5R 0805,
  14,661 in stock, CAD $0.51 ea at qty 10.
  https://www.digikey.ca/en/products/detail/kyocera-avx/0805ZD226MAT2A/3081438

Pinout of the Gigadevice substitute was not verified from the DigiKey
page; confirm against its datasheet (standard: 1 CS, 2 SO, 3 WP, 4 GND,
5 SI, 6 SCLK, 7 HOLD, 8 VCC) and command compatibility before relying
on it. Exact PUYA from LCSC avoids that question entirely.
Winbond W25Q80 variants on DigiKey are 208 mil body — do not order
those for this footprint.

## Gate

Order parts once Mike picks a fabricator/quantity (10 PCBWay vs 12
OSH Park changes counts). Exact-chip stock (180) is the only scarcity
pressure; everything else is plentiful.

## Order placed 2026-12-15

LCSC order **WM2612160244**, paid US$18.79, status In Progress at verification.
Mike increased chips from the prepared 15 to 30 during checkout.

- 30 × C7419754 P25D80SH-SSH-IT @ $0.2599 = $7.80
- 20 × C380338 22 µF 0805 @ $0.1009 = $2.02
- Merchandise $9.82 + handling $3.00 + 4PX shipping $5.97 = $18.79 USD
- 4PX estimate 8–13 business days
