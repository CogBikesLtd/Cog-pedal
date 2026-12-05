# Contributing

Thanks for helping improve the CoG Flat Pedal. Because this is a safety-critical part, changes are judged on safety first.

**Most wanted right now:** measured internal dimensions of the Race Face Chester MY24 axle stack (941-00-002 / 941-00-003). See `docs/MEASURE_YOUR_KIT.md`. Calliper photos are very welcome.

## How to contribute

1. Email **cogbikes@mail.com** first, describing the problem or idea. Fit problems, print results, test results and failures are all very welcome, and photos help. The repository Issues page is not monitored.
2. Fork the repository, make your change on a branch, and open a **Pull Request**.
3. Add a line to `CHANGELOG.md` and to the modification table in `NOTICE.md` (date, your name, what you changed). The licence requires this for modified versions.

## File rules

- **The source of truth is `source/params.py` and `source/build.py`.** Change parameters or features there, then regenerate the STEP and STL files by running `python source/build.py`. Commit the source and the regenerated files together.
- If you work in another CAD package (FreeCAD, Fusion, Onshape, SolidWorks…), also commit a **STEP** export and, if possible, your native file under `cad/contrib/<your-name>/`.
- STL exports must be watertight, in millimetres, in print orientation, with a chordal tolerance of 0.01 mm or less.
- Don't commit G-code or slicer project files. They're printer-specific. Attach them to a Release instead.
- Do not commit files you do not have the right to share, including manufacturers' CAD data.

## Structural changes

Any change to wall thickness, pin geometry, rails, windows, bores, bevels, print orientation or material must explain in the PR:
- what load case it affects (foot load, pin shear, rock strike, axle retention) and why it is at least as safe as before;
- FEA results or physical test results where available (state the material, process and print settings);
- printability: orientation, supports and minimum wall.

Keep the design support-free in its print orientation (45° rule), keep threads out of the plastic, and keep the steel axle doing the axle's job.

## Licence of contributions (Developer Certificate of Origin)

By submitting a contribution you certify that:
1. you created it, or otherwise have the right to submit it under the CERN-OHL-P-2.0;
2. to your knowledge it does not infringe anyone else's patents, design rights, copyright or trade marks;
3. you license it under the **CERN-OHL-P-2.0**, and you understand it will be public and may be redistributed.

Sign off each commit with `git commit -s` to confirm this.

## Trade marks

Contributions don't give anyone the right to use the COG BIKES names or logos. See `NOTICE.md` section 7.
