# Publishing this repository (free)

Canonical source location: **https://github.com/CogBikesLtd/cog-pedal**

A public GitHub repository costs nothing, and GitHub shows STL files as interactive 3D previews in the browser.

## Before you publish (pre-release checklist)

- [ ] Measure a Race Face MY24 Chester kit and update `source/params.py` (see `docs/MEASURE_YOUR_KIT.md`).
- [ ] Run `python source/build.py`, print the fit-test barrel and confirm the fit.
- [ ] Commit the regenerated files: `git commit -am "Measured hardware dimensions"`.

## With GitHub Desktop (recommended, no command line)

1. Install **GitHub Desktop** from desktop.github.com and sign in as **CogBikesLtd**.
2. Choose **File → Add local repository…** and pick the unzipped `cog-pedal` folder. It's already a git repository, with the v0.1.0 pre-release committed and tagged.
3. Click **Publish repository**. Name: `cog-pedal`. **Untick "Keep this code private"**. Publish.
4. On github.com, open the repository → **Settings → General → Features** and untick **Issues** (and Discussions). Contact is by email (cogbikes@mail.com) and the repository isn't monitored.
5. On the repository front page, click ⚙ next to **About**:
   - Description: `Concave DH flat pedal, open hardware, 3D-printable in nylon with printed pins, runs on Race Face Chester spares (CERN-OHL-P-2.0)`
   - Topics: `open-hardware`, `bicycle`, `mtb`, `pedal`, `flat-pedal`, `3d-printing`, `nylon`, `cern-ohl`
6. Make a release: **Releases → Draft a new release**. Choose tag `v0.1.0` (GitHub Desktop pushes it; if it isn't listed, type `v0.1.0` and create it). Title: `CoG Flat Pedal v0.1.0 (pre-release)`. **Tick "Set as a pre-release"**. Attach the release zip and, optionally, the sliced G-code (it's printer-specific, so it isn't committed). Then **Publish release**. Link people to the release page.

## With the command line (alternative)

```bash
cd cog-pedal
git remote add origin https://github.com/CogBikesLtd/cog-pedal.git
git push -u origin main --tags
```

Create the empty public repository `cog-pedal` on github.com first, with no README and no licence. To push, you need to be signed in, either through the GitHub CLI (`gh auth login`) or with a personal access token.

## Also worth posting (free)

- **Printables.com** and **Thingiverse**: upload the STL files plus `images/`. Choose the licence "CERN-OHL-P" (or "Other" and link to `LICENSE`), and link back to https://github.com/CogBikesLtd/cog-pedal as the canonical source. State the Race Face part numbers clearly in the description.
- **CoG Bikes website:** link to the release page, next to the CoG Moto Stem, with the safety warning from the README.
