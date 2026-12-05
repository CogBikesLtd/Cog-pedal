# Print orientation: why axle-vertical

![print orientation](../images/print_orientation.png)

## The rule

FDM parts are strong **within** a layer and weak **across** layers. Interlayer strength is typically 50–80% of in-plane strength for nylon, and lower for carbon/glass-filled nylon. So you orient the part to keep the big stresses in the plane of the layers.

Frame used below: **X** runs along the axle, **Y** is fore-aft, **Z** is the platform normal (foot load direction).

## The loads

| Load case | Where it goes | Stress direction in the body |
|---|---|---|
| Rider weight / pedalling (Z) | Platform → wings → barrel → bushing & bearing → steel axle | Wings bend about X, so stresses run along **Y** |
| Toe/heel bias | Same path, larger lever arm | **Y** |
| Shoe shear on pins (fore-aft & lateral) | Pins bend at the root | Along the pin axis (**Z**) |
| Rock strike on leading edge (Y and up/down Z) | Leading rail → platform plate → barrel | Plate bends in **Y**; the rail bends in **X** |
| Strike on outboard end (X) | End rail → body | Compression in **X** |

The steel axle carries the bending along the axle. The nylon barrel is supported at both ends by the bushing and the bearing, so it sees much less X-bending than you'd expect.

## Options compared

| | A: Flat (platform on bed) | **B: Axle vertical, inboard face down (recommended)** | C: Standing on leading edge |
|---|---|---|---|
| Layer planes | XY | **YZ** | XZ |
| Wing bending (Y stresses) | in-plane ✅ | **in-plane ✅** | across layers ❌ |
| Pin root bending (Z) | across layers ❌: pins snap off at a layer line | **in-plane ✅** | in-plane ✅ |
| Rock strike: plate bending (Y) | in-plane ✅ | **in-plane ✅** | across layers ❌ |
| Rock strike: rail bending (X) | in-plane ✅ | across layers ⚠️ (rail backed by solid plate, see below) | in-plane ✅ |
| Bearing & bushing bores | horizontal: oval, needs supports ❌ | **vertical: round, accurate, no supports ✅** | horizontal ❌ |
| Supports | pins + concave on the bed face ❌ | **none ✅** | bore + windows ⚠️ |
| Bed footprint / warping | large, flat | ~88 × 19 mm end face + 6 mm brim | thin edge, tall |

**B wins.** The two loads that break pedals (wing bending from foot load, and pin shear) are in-plane. The bores print round and true, so the bushing and bearing press fits are repeatable. It prints with **zero supports**, so there's no support scarring on the riding faces or the bearing seats.

## How the design is tuned for B

- **The badge windows are the exact logo outline.** I didn't reshape them for printing. The ring tips are sharp and print cleanly. The round top (outboard side) of each planet is a short unsupported arch, about Ø 16 mm and 18–21 mm deep. Nylon bridges it with at most a slight droop inside the window. That's cosmetic, not structural, so supports aren't needed. If your printer struggles, slow the bridges or use the rev 2 "logo" style, which has pointed tops.
- **The engraved wording** on the leading faces is on vertical walls in the print, 0.8 mm deep. It needs no supports, and being recessed keeps it safe from rock strikes. COG is solid lettering and prints cleanly with any nozzle. BIKES uses the logo's outline letters, with lines and gaps of about 0.55 mm. That's at the limit of a 0.4 mm nozzle, so for crisp outlines print with a 0.25–0.3 mm nozzle or use SLS/MJF. With a 0.4 mm nozzle the outlines will be readable but soft.
- **Pins are diamond-section** with the vertices on ±X and ±Y. Every downward-facing pin face is at 45°, so they print without support. The sharp edges also bite the shoe. Their root runs across many layers within each layer plane.
- **The bore stack** has 45° cones wherever a step would otherwise face down (seal → bushing → mid bore → shoulder). The bushing bottoms out on a 45° cone. The bearing seats on a flat floor that faces up in print, so it's clean.
- **The inboard corners are 45° chamfers, not radii.** They sit on the bed, and a radius there would be an unsupported overhang. The outboard corners are radiused, which is fine at the top of the print.
- **The one weak axis (the X-bending of the leading rail)** is handled by the platform itself. With the logo windows, the rail is backed by solid plate along most of its length, rather than spanning between ribs. The leading edges also have **3 mm 45° rock-strike bevels**, so most strikes glance off instead of hitting square.

## Slicer settings that matter (see `docs/slicer/`)

- **6 perimeters.** The walls carry the load, and at 6 × 0.45 mm the pins come out effectively solid.
- **45% gyroid infill.** It's isotropic and tough, and it doesn't create a weak plane.
- **Seam: "aligned"**, so PrusaSlicer tucks it into the sharp window corners. Never put it on the leading rails: a seam is a crack starter.
- Minimal part cooling for nylon (0–20%), with 40% fan for bridges only. **Use an enclosed printer.**
- **Dry the filament** (PA: 70–80 °C for 6–12 h) before printing. Wet nylon prints weak and stringy.
- After printing, condition the parts: leave them a few days in normal room humidity, or a short soak in warm water. Nylon gets much tougher when it holds some moisture. Dry-as-printed nylon is at its most brittle.

## Material notes

- **PA12 / PA11:** the toughest under impact and the most forgiving. It's the best choice for rock strike. The body has some flex.
- **PA6 / PA66:** stiffer and stronger, a bit more brittle when dry.
- **PA-CF / PA-GF:** the stiffest body, but layer adhesion is weaker and impact toughness is lower. Fine for trail. For DH and rocks, unfilled PA12/PA6 is the safer choice.
