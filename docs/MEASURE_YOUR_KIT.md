# Measure your kit before printing bodies

Race Face don't publish the internal dimensions of the Chester (2024+) axle stack. The hardware values in `source/params.py` are **engineering estimates**. Measure your own parts with digital calipers, update the values, and rebuild.

| `params.py` name | What to measure | Shipped estimate |
|---|---|---|
| `BUSHING_OD` | Outside diameter of the DU bushing (941-00-003) | 14.0 |
| `BUSHING_LEN` | Bushing length | 16.0 |
| `BEARING_OD` | Outboard cartridge bearing OD | 13.0 |
| `BEARING_W` | Bearing width | 5.0 |
| `BEARING_SHOULDER_D` | Must be **bigger** than the bearing's inner-race OD and **smaller** than `BEARING_OD`, so it seats on the outer race only | 10.0 |
| `SEAL_CB_D` / `SEAL_CB_DEPTH` | Seal OD and how far it sits into the body (fit a seal on the axle and look) | 15.5 / 2.5 |
| `MID_BORE_D` | Largest axle diameter that has to pass between the bushing and the bearing, plus 0.5 mm | 12.5 |
| `AXLE_SEAT_LEN` | **The critical one.** On the axle: distance from the seal/shoulder face to the outboard face of the bearing once it's sitting on its journal. Equivalently, on a real Chester body: the inboard face to the bearing's outer face | 95.0 |
| `NUT_CB_D` | Nut across-corners + socket wall clearance. An 8 mm deep socket is about 12 mm OD | 13.5 |

### Fastest way to get them

If you have (or can borrow) a Chester pedal, pull it apart. Measure the body bores directly and copy them across, then make `BORE_COMP` −0.05 to −0.1 for a press fit in a printed bore.

## Fit test

1. `python source/build.py`
2. Print `stl/CoG_Flat_Pedal_FitBarrel_print.stl` (axle vertical, about 1.5 h). It has the full-length bore stack with no platform.
3. Check:
   - The bushing presses in by hand or vice and bottoms on the cone without cracking the barrel.
   - The bearing presses in and bottoms on its shoulder.
   - The axle goes through, the nut threads on, and you can get the 8 mm deep socket on the nut.
   - Once it's torqued to **6–7 Nm** (Race Face spec), the axle spins freely with **no end-float**.
4. **Too tight:** increase `BORE_COMP` by +0.05. **Too loose:** decrease it. Rebuild and re-print.

If the axle has end-float or binds once the nut is torqued, `AXLE_SEAT_LEN` is wrong. Adjust it in 0.2 mm steps.
