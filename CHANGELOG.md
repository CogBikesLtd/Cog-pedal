# Changelog

All notable changes to the CoG Flat Pedal design are recorded here. If you modify and redistribute this design, the CERN-OHL-P-2.0 (section 3.3) requires you to add a notice stating that you modified it, with the date and a brief description. Add it here and in `NOTICE.md` section 5.

Format: release version · date · design revision · author.

## v0.1.0 (pre-release), 2026-12-05, design rev 1, COG BIKES LIMITED

First public pre-release, nylon edition.

- Parametric CadQuery source (`source/params.py`, `source/build.py`).
- Concave DH platform 112 × 108 mm: 18 mm thick at the axle, 21 mm at the leading edges, 1.5 mm cylindrical concave per face. Reversible.
- 10 printed pins per side, diamond section (6 → 3.6 mm), 4 mm tall, with vertices on the axle and fore-aft axes so they print without support.
- Frame: 10 mm leading and trailing rails, 9 mm end rails, 2 cross-ribs per side (about 27 mm rail spans), and windows with 45° outboard roofs.
- 3 mm × 45° rock-strike bevels on all four leading-edge arrises. 45° inboard corner chamfers, R10 outboard corners.
- Bore stack for the Race Face Chester MY24 axle kit (941-00-002) and rebuild kit (941-00-003): seal counterbore, DU bushing seat on a 45° cone, mid clearance bore, bearing shoulder and seat, outboard nut and socket counterbore. **Dimensions are estimates pending measurement.**
- Press-fit printed end cap with crush ribs and a service notch.
- Fit-test barrel (bore stack only) for checking the hardware before printing bodies.
- Print orientation: axle vertical, inboard face on the bed, no supports. The rationale is in `docs/PRINT_ORIENTATION.md`.
- PrusaSlicer profile (6 walls, 45% gyroid, nylon), STEP assembly with reference hardware envelopes, and print-oriented STL files.
- Added the CERN-OHL-P-2.0 licence, NOTICE, safety disclaimer, README and contributing guide, following the format of the CoG Moto Stem (https://github.com/CogBikesLtd/cog-stem).
- Canonical source: https://github.com/CogBikesLtd/cog-pedal.

### Open items before v1.0.0
- Measure a genuine MY24 Chester kit and confirm `AXLE_SEAT_LEN`, the bushing, bearing and seal dimensions, and `BORE_COMP`.
- Fit test, then a riding test. Static, impact and fatigue checks against ISO 4210-8 as the target.
