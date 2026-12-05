# CoG Flat Pedal: concave DH flat pedal (nylon edition)

**Open hardware by [COG BIKES LIMITED](NOTICE.md)** · Release **v0.1.0 (pre-release)** · Design rev **3** · 5 December 2026
Licence: **CERN-OHL-P-2.0** · Source: https://github.com/CogBikesLtd/cog-pedal

![CoG Flat Pedal](images/hero.png)

![Top view: CoG badge windows](images/top_view.png)

![Front face: COG BIKES](images/front_face.png)

A concave downhill flat pedal that you 3D-print in nylon. The **pins are printed as part of the body**, so there are no screw-in pins. It runs on an **off-the-shelf axle, bushing and bearing set that you can buy as spares**: the Race Face Chester (2024+) service parts. You print the body; Race Face make the parts that spin. When the printed pins wear out, print a new body and move the hardware across.

> ⚠️ **SAFETY WARNING: READ FIRST**
> A pedal is a safety-critical part. If it breaks or comes off while you're riding, you can be seriously injured or killed. This nylon edition **hasn't** been tested or certified to any standard. Its strength depends on how it's made. **You make, fit and ride it entirely at your own risk.** See [`DISCLAIMER.md`](DISCLAIMER.md). By using the files you accept it.

> 🚧 **Pre-release.** Race Face don't publish the internal dimensions of the Chester axle stack, so the bore sizes in design rev 3 are **engineering estimates**. Before printing bodies, measure your kit and print the fit-test barrel: see [`docs/MEASURE_YOUR_KIT.md`](docs/MEASURE_YOUR_KIT.md).

---

## Contents

| Path | What it is |
|---|---|
| `cad/CoG_Flat_Pedal_nylon_v1_assembly.step` | STEP assembly: body + end cap, with **reference envelopes** of the Race Face axle, bushing and bearing |
| `cad/CoG_Flat_Pedal_nylon_v1_Body.step`, `…_EndCap.step` | Individual parts (make **2 bodies + 2 end caps**) |
| `cad/CoG_Flat_Pedal_nylon_v1_FitBarrel.step` | Fit-test barrel: the full bore stack with no platform |
| `stl/CoG_Flat_Pedal_Body_print_x2.stl` | Body, oriented for printing. **Print two** (left and right are identical) |
| `stl/CoG_Flat_Pedal_EndCap_print_x2.stl` | End cap. **Print two** |
| `stl/CoG_Flat_Pedal_FitBarrel_print.stl` | Fit-test barrel. Print one **before** the bodies |
| `source/params.py` · `source/build.py` | Parametric CadQuery source. Change a number in `params.py`, run `build.py`, and everything regenerates |
| `docs/PRINT_ORIENTATION.md` | Why the body prints axle-vertical: load cases, layer direction, rock strike |
| `docs/MEASURE_YOUR_KIT.md` | Which hardware dimensions to measure, and the fit-test procedure |
| `docs/slicer/` | PrusaSlicer profile with the strength settings |
| `docs/PUBLISHING.md` | How to publish this repository |
| `LICENSE` · `NOTICE.md` · `DISCLAIMER.md` | Licence, copyright and trade-mark notices, safety disclaimer |
| `CONTRIBUTING.md` · `CHANGELOG.md` | How to contribute; revision history |

## Key dimensions

| Feature | Value |
|---|---|
| Platform | **112 mm** along the axle × **108 mm** fore-aft (generic large DH size) |
| Thickness | **18 mm** at the axle, **21 mm** at the leading edges (1.5 mm cylindrical concave per face), about 29 mm over the pin tips |
| Pins | **10 per side**, printed, diamond section 6 → 3.6 mm, **4 mm** tall |
| Windows | **6 × CoG Bikes badge**, cookie-cutter outline traced from the logo artwork, 28 mm wide, 3 each side of the axle |
| Wording | **COG BIKES** engraved 0.8 mm deep on both leading faces, 12.5 mm high, traced from the logo artwork (BIKES keeps its outline-letter style). Reads correctly from in front of each face |
| Leading edges | 3 mm × 45° rock-strike bevels, top and bottom |
| Axle thread | 9/16" × 20 TPI (Race Face Chester axle) |
| Reversible | Yes, both faces are riding faces. Left and right bodies are identical |
| Mass (FDM PA12, 6 walls, 45% gyroid) | Body ≈ 135 g each (≈ 150 g in PA6). Add the Race Face hardware |

## Bill of materials (one pair)

| Qty | Part | Notes |
|---|---|---|
| 2 | Printed body `CoG_Flat_Pedal_Body` | Identical left and right |
| 2 | Printed end cap `CoG_Flat_Pedal_EndCap` | Presses into the outboard counterbore |
| 1 | **Race Face 941-00-002** Pedal Axle Kit, Chester MY24 | Left + right axles and nuts |
| 1 | **Race Face 941-00-003** Pedal Rebuild Kit, Chester MY24 | Bushings, bearings, seals (the kit's end caps aren't used) |
| ✔ | Waterproof bearing grease | Axle and bores |

**Don't use** the pre-2024 Chester kits (F11007 / F11008). They're a different design.
You don't need a pin kit: the pins are printed.

## Making the parts

### FDM (home printer): the design is optimised for this
Only use an enclosed printer, a hardened nozzle for filled grades, and dry filament.

| Setting | Value |
|---|---|
| Material | **PA12 / PA11** (toughest under rock strike) or **PA6/66**. PA-CF/GF gives a stiffer body but is less tough on impact. Not PLA, PETG, ABS or ASA |
| Drying | Dry the filament before printing (typically 70–80 °C for 8 h or more) and print from a dry box |
| Layer height | 0.20 mm |
| Walls / perimeters | **6** (the pins come out effectively solid) |
| Top/bottom layers | 6 |
| Infill | **45% gyroid** |
| Orientation | **As supplied in the STL: axle vertical, inboard (crank-side) face on the bed.** Don't rotate it. |
| Supports | **None.** The round top of each badge window is a short unsupported arch (about Ø 16 mm). Nylon bridges it with at most a slight droop, inside the window, which is cosmetic. The pins are diamond-section and the bore steps are 45° cones |
| Brim | 6 mm (nylon warps) |
| Seam | Aligned, in the sharp window corners, **never on the leading-edge rails** |
| Conditioning | After printing, leave the parts for a few days in room humidity before riding. Nylon is at its most brittle when bone dry |

The full profile is in [`docs/slicer/`](docs/slicer/). The reasoning is in [`docs/PRINT_ORIENTATION.md`](docs/PRINT_ORIENTATION.md).

![Print orientation](images/print_orientation.png)

**Why axle-vertical?** The loads that break pedals are the platform bending under your foot and the shoe shearing the pins. In this orientation both of them run **along** the layers, not across them. The bearing and bushing bores print round and true, and nothing needs support. If you print it flat instead, the pins snap off along a layer line.

### SLS or MJF nylon (print service)
Upload `CoG_Flat_Pedal_Body_print_x2.stl` (order 2) and the end caps. Use **PA11** or PA12, not glass-bead filled grades. Powder-bed parts are nearly isotropic, so orientation matters much less. Bores may need reaming to size.

## Assembly

![Exploded view](images/exploded.png)

Follows the Race Face Chester (2024+) service procedure. Tools: 8 mm deep socket, torque wrench, grease, a small vice or bearing press.

1. **Prepare the bores.** Remove the brim and any elephant's foot from the inboard face, and lightly deburr the bore entries.
2. **Bushing.** Press it in from the **inboard** face, chamfered end first, until it bottoms on the 45° cone.
3. **Bearing.** Press it in from the **outboard** end, on the outer race only, until it bottoms on its shoulder.
4. **Seal.** Fit it on the axle with the small arrow facing the pedal body.
5. **Axle.** Grease it thoroughly and slide it in from the inboard side. The left axle has the extra groove near the threads.
6. **Nut.** The left nut is black, the right nut is silver. **The right-side nut is reverse-threaded.** Torque to **6–7 Nm**. The body should spin freely with **no end-float**.
7. **End cap.** Press it into the outboard counterbore. The crush ribs hold it. Lever it out at the notch for servicing.
8. **Fit to the cranks.** Grease the threads. The left pedal is reverse-threaded into the crank.

## Testing before you ride

- **Static:** with the pedal on the crank, stand on the outboard end and on the leading edge, with full body weight, both faces. Look for creaking, whitening or cracks.
- **Inspect after every ride.** Check the barrel, around the logo windows, the pin roots and the leading-edge rails. Check for play in the body.
- **Replace immediately** after a big rock strike, any visible whitening (crazing) or cracking, or when the pins are worn.
- If you have access to a test rig, **ISO 4210-8** describes the bicycle pedal tests (static strength, impact and dynamic durability). Treat them as the target, not as something this design has passed.

## Licence, notices and trade marks

- Design and documentation: **CERN Open Hardware Licence v2, Permissive** ([`LICENSE`](LICENSE), unmodified). You can make, modify and sell parts, commercially or not, as long as you keep the notices in [`NOTICE.md`](NOTICE.md) with them and mark your modifications.
- You don't need to mark the physical parts.
- "COG BIKES", "CoG Bikes" and the logos are trade marks of COG BIKES LIMITED. Don't sell parts as official COG BIKES products: see [`NOTICE.md`](NOTICE.md) section 7.
- **The badge windows and the wording are the COG BIKES logo.** You can print them for your own use. **If you sell or supply parts, build the unbranded version:** set `WINDOW_STYLE = "pentagon"` and `WORDS = False` in `source/params.py`, unless COG BIKES LIMITED has given you written permission. See [`NOTICE.md`](NOTICE.md) section 7.
- "Race Face" and "Chester" are trade marks of their respective owners. This design is made to be **compatible with** their service parts, and isn't affiliated with or endorsed by Race Face or Fox Factory.

## Support STEM education 🎓

If this design saved you money, please consider a donation or gift to a charity, school club, makerspace or youth programme that supports **science, technology, engineering and maths** education. It's voluntary, and it's how we'd like to be thanked.

## Revision history

| Release | Date | Design rev | Notes |
|---|---|---|---|
| v0.1.0 | 2026-12-05 | 3 | First pre-release, with CoG badge windows and engraved wording. Hardware bore dimensions are estimates pending measurement of a Race Face MY24 kit. See [`CHANGELOG.md`](CHANGELOG.md). |

---
© 2026 COG BIKES LIMITED · Company no. 15953214 · Registered in England and Wales · Registered office: 8 Waterhole Avenue, Corsham, Wiltshire, SN13 0FG · Contact: cogbikes@mail.com (the repository Issues page is not monitored)
