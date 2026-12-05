# NOTICE

**CoG Flat Pedal: concave DH flat pedal, nylon edition**
Release **v0.1.0 (pre-release)** · Design revision **3** · Released **5 December 2026**

---

## 1. Copyright

Copyright © 2026 **COG BIKES LIMITED**

| | |
|---|---|
| Company number | 15953214 (registered in England and Wales) |
| Registered office | 8 Waterhole Avenue, Corsham, Wiltshire, SN13 0FG, England |
| Incorporated | 12 September 2024 |
| Contact | cogbikes@mail.com |

## 2. Licence

This design ("Covered Source") is licensed under the
**CERN Open Hardware Licence Version 2 – Permissive (CERN-OHL-P-2.0)**.
The full, unmodified licence text is in [`LICENSE`](LICENSE).

The Licensor specifies **version 2.0** of the CERN-OHL-P, "or any later version" (see section 7.3 of the licence).

SPDX identifier: `CERN-OHL-P-2.0`

You may use, copy, modify, make, sell and distribute the design and products made from it, commercially or not, as long as you keep these Notices with it (licence sections 3 and 4).

## 3. Canonical source location

The latest Covered Source is published at:

**https://github.com/CogBikesLtd/cog-pedal**

## 4. Covered Source in this release

| Path | Contents |
|---|---|
| `cad/` | STEP AP214 assembly and parts (body, end cap, fit-test barrel) |
| `stl/` | Print-ready meshes in print orientation: body (print two), end cap (print two), fit-test barrel |
| `source/params.py`, `source/build.py` | Parametric CadQuery source that generates all of the above |
| `docs/`, `images/`, `*.md` | Documentation, slicer profile and images |

**Not Covered Source:** the Race Face Chester axle, bushing, bearing, seal and nut (941-00-002, 941-00-003) are third-party products. They aren't supplied with this design and aren't licensed by it. The hardware shapes in `cad/CoG_Flat_Pedal_nylon_v1_assembly.step` are simplified reference envelopes drawn by COG BIKES LIMITED for fit-checking only. They aren't the manufacturer's data.

## 5. Modification notices (required by licence section 3.3)

If you modify and Convey this design, you must keep these Notices and **add your own notice stating that you modified it, with the date and a short description of the change**. Use the table below (or `CHANGELOG.md`):

| Date | Modified by | Description of modification |
|---|---|---|
| 2026-12-05 | COG BIKES LIMITED | Original pre-release v0.1.0 (nylon edition, design rev 3: CoG badge windows and engraved wording). |

## 6. Product marking

You **don't need** to mark Products with the COG BIKES name. Under licence section 4, if you Convey a Product (for example, you sell or give away a printed pedal), you must make sure the recipient has access to these Notices. A printed copy or a link to the canonical source location above is enough.

## 7. Trade marks and brand

"COG BIKES", "CoG Bikes", "CoG" when used for bicycles and bicycle components, and the associated logos are trade marks of COG BIKES LIMITED.

- This licence grants **no right** to use those names or logos, except factually to credit the origin of the design (see licence section 7.2).
- You may make and sell parts from this design, but you must **not** market, brand or describe them as official, approved, tested or endorsed COG BIKES products. You must not use the names or logos in a way that suggests COG BIKES LIMITED made, checked or stands behind your part.
- **Logo in the design.** In the default build, the window shapes and the engraved wording reproduce the COG BIKES logo. The logo artwork (`images/cog_bikes_logo.jpg`) and its traced outlines (`source/logo_outlines.json`) are included so that the design can be rebuilt. They are made available under the licence as part of the Covered Source **for that purpose only**. They are not a licence to use the trade marks. You may make Products bearing the logo for your own use. Anyone who sells, supplies or otherwise Conveys Products must build the unbranded version (`WINDOW_STYLE = "pentagon"`, `WORDS = False` in `source/params.py`), unless COG BIKES LIMITED has given written permission.
- A factual statement such as *"Based on the CoG Flat Pedal open hardware design by COG BIKES LIMITED (CERN-OHL-P-2.0)"* is welcome.

"Race Face" and "Chester" are trade marks of their respective owners. They're used here only to identify compatible service parts. COG BIKES LIMITED isn't affiliated with or endorsed by Race Face or Fox Factory.

## 8. Supporting STEM education (voluntary)

This design is free. If it saves you money or helps your business, COG BIKES LIMITED encourages you to make a voluntary donation or gift to a charity or school programme supporting **STEM** (science, technology, engineering and mathematics) education. That could be, for example, a local school engineering club, a makerspace, or a youth cycling-mechanics programme. This is a request, not a condition of the licence.

## 9. Disclaimer

The design and any Products are provided **"as is"**, without warranty, and at your own risk. Read [`DISCLAIMER.md`](DISCLAIMER.md) before making or using a part. Licence section 5 (Disclaimer and Liability) applies in full.
