"""
CoG Flat Pedal - concave DH flat pedal, parametric source (CadQuery)
===================================================================

Copyright (c) 2026 COG BIKES LIMITED (Company No. 15953214)
Licensed under CERN-OHL-P-2.0. See LICENSE and NOTICE.md.

Printed nylon pedal body with integral printed pins, built around the
Race Face Chester (2024+) service axle and internals (941-00-002 / 941-00-003).

Run:   pip install cadquery
       python source/build.py         -> regenerates everything in cad/ and stl/
Edit:  source/params.py               -> all dimensions (hardware values are estimates - measure!)

Coordinate system (mm):
  X along the axle, X=0 at the inboard (crank-side) face, +X outboard.
  Y fore-aft (body symmetric), Z platform normal. Both faces are riding faces.

Outputs (design rev 3 - CoG badge windows + wording):
  cad/CoG_Flat_Pedal_nylon_v1_Body.step        pedal body (make 2 - L and R are identical)
  cad/CoG_Flat_Pedal_nylon_v1_EndCap.step      press-fit end cap (make 2)
  cad/CoG_Flat_Pedal_nylon_v1_FitBarrel.step   fit-test barrel: bore stack only
  cad/CoG_Flat_Pedal_nylon_v1_assembly.step    body + end cap + REFERENCE hardware envelopes
  stl/CoG_Flat_Pedal_Body_print_x2.stl         in print orientation - print two
  stl/CoG_Flat_Pedal_EndCap_print_x2.stl       print two
  stl/CoG_Flat_Pedal_FitBarrel_print.stl       print one, before the bodies
"""
import math
import os
import sys

import json

import cadquery as cq

sys.path.insert(0, os.path.dirname(__file__))
from params import *  # noqa: E402,F403

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CAD = os.path.join(ROOT, "cad")
PRINT = os.path.join(ROOT, "stl")
os.makedirs(CAD, exist_ok=True)
os.makedirs(PRINT, exist_ok=True)

L, W = BODY_LEN, BODY_WID
HW = W / 2.0
H0 = T_CENTRE / 2.0                     # half thickness at centreline
R_CONC = HW ** 2 / (2.0 * CONCAVE)      # radius of the concave cylinder
H_EDGE = H0 + CONCAVE                   # half thickness at leading edge


def surf_z(y):
    """Height of the top riding surface at fore-aft position y."""
    return H0 + R_CONC - math.sqrt(R_CONC ** 2 - y ** 2)


# ------------------------------------------------------------------ outline
def outline():
    c, r = INBOARD_CHAMFER, OUTBOARD_RADIUS
    s = math.sin(math.pi / 4)
    wp = (
        cq.Workplane("XY")
        .moveTo(c, -HW)
        .lineTo(L - r, -HW)
        .threePointArc((L - r + r * s, -HW + r - r * s), (L, -HW + r))
        .lineTo(L, HW - r)
        .threePointArc((L - r + r * s, HW - r + r * s), (L - r, HW))
        .lineTo(c, HW)
        .lineTo(0, HW - c)
        .lineTo(0, -HW + c)
        .close()
    )
    return wp.extrude(2 * H_EDGE + 2).translate((0, 0, -H_EDGE - 1))


def concave_cut(body):
    for sgn in (1, -1):
        cyl = (
            cq.Workplane("YZ")
            .circle(R_CONC)
            .extrude(L + 20)
            .translate((-10, 0, sgn * (H0 + R_CONC)))
        )
        body = body.cut(cyl)
    return body


def lead_edge_bevels(body):
    """45 deg rock-strike bevels on the leading/trailing edges, top and bottom."""
    c = LEAD_EDGE_CHAMFER
    for sy in (1, -1):
        for sz in (1, -1):
            ze = sz * H_EDGE
            tri = (
                cq.Workplane("YZ")
                .polyline([
                    (sy * (HW - c), ze + sz * 0.6),          # a bit beyond surface
                    (sy * (HW + 1), ze + sz * 0.6),
                    (sy * (HW + 1), ze - sz * (c + 1)),
                ])
                .close()
                .extrude(L + 20)
                .translate((-10, 0, 0))
            )
            body = body.cut(tri)
    return body


# ------------------------------------------------------------------ windows
def window_profiles():
    """Pentagon windows: flat inboard end, 45 deg 'roof' at the outboard end
    so they print without support when the body stands axle-vertical."""
    y_in, y_out = SPINE_HALF, HW - RAIL_W
    span = y_out - y_in
    x0, x1 = END_RAIL_W, L - END_RAIL_W
    n_win = N_RIBS + 1
    win_len = (x1 - x0 - N_RIBS * RIB_W) / n_win
    roof = span / 2.0
    wins = []
    for sy in (1, -1):
        for i in range(n_win):
            xa = x0 + i * (win_len + RIB_W)
            xb = xa + win_len
            if xb - xa < roof + 2:
                raise ValueError("windows too short for 45 deg roof")
            ya, yb = sy * y_in, sy * y_out
            ym = sy * (y_in + span / 2)
            # the outboard-most window must clear the outboard corner radius & pins
            pts = [(xa, ya), (xa, yb), (xb - roof, yb), (xb, ym), (xb - roof, ya)]
            wins.append(pts)
    return wins


def logo_windows():
    """CoG Bikes planet-and-ring windows (one per side of the spine), as XY solids.

    Planet: circle, turned into a teardrop pointing +X (outboard) so its top is a
    45 deg 'roof' in the axle-vertical print orientation, then split by a solid
    band - the ring passing in front of the planet, as in the logo.
    Ring lobes: two sharp diamonds on the same axis either side of the planet.
    """
    a = math.radians(LOGO_TILT)
    ext = 2 * H_EDGE + 10
    out = []
    for sy in (1, -1):
        yc = sy * (SPINE_HALF + (HW - RAIL_W - SPINE_HALF) / 2)
        # +Y side ring descends towards outboard like the logo; -Y side mirrored
        ang = -a if sy > 0 else a
        u = (math.cos(ang), math.sin(ang))
        n = (-u[1], u[0])

        # planet teardrop: circle + 45 deg tangents to an apex on +X
        r = PLANET_R
        t = math.sqrt(2) / 2
        planet = cq.Workplane("XY").center(LOGO_X, yc).circle(r).extrude(ext)
        roof = (cq.Workplane("XY")
                .polyline([(LOGO_X + r * t, yc + r * t), (LOGO_X + r * math.sqrt(2), yc),
                           (LOGO_X + r * t, yc - r * t), (LOGO_X, yc)]).close().extrude(ext))
        planet = planet.union(roof)
        band = (cq.Workplane("XY").center(LOGO_X, yc)
                .transformed(rotate=(0, 0, math.degrees(ang)))
                .rect(4 * r, RING_BAND_W).extrude(ext))
        planet = planet.cut(band)
        out.append(planet.translate((0, 0, -H_EDGE - 5)))

        # ring lobes (diamonds) on the ring axis
        t0 = r + PLANET_RIM
        for s in (1, -1):
            c0 = (LOGO_X + s * u[0] * t0, yc + s * u[1] * t0)
            c1 = (LOGO_X + s * u[0] * (t0 + LOBE_LEN), yc + s * u[1] * (t0 + LOBE_LEN))
            cm = ((c0[0] + c1[0]) / 2, (c0[1] + c1[1]) / 2)
            pts = [c0,
                   (cm[0] + n[0] * LOBE_HALF_W, cm[1] + n[1] * LOBE_HALF_W),
                   c1,
                   (cm[0] - n[0] * LOBE_HALF_W, cm[1] - n[1] * LOBE_HALF_W)]
            lobe = cq.Workplane("XY").polyline(pts).close().extrude(ext)
            out.append(lobe.translate((0, 0, -H_EDGE - 5)))
    return out


def _logo_data():
    with open(os.path.join(os.path.dirname(__file__), "logo_outlines.json")) as f:
        return json.load(f)


def badge_windows():
    """Cookie-cutter windows: the CoG Bikes badge silhouette, BADGE_PER_SIDE each
    side of the spine, all the same way up (as seen from above)."""
    pts = _logo_data()["badge"]
    ext = 2 * H_EDGE + 10
    x0, x1 = END_RAIL_W, L - END_RAIL_W
    pitch = (x1 - x0) / BADGE_PER_SIDE
    out = []
    for sy in (1, -1):
        yc = sy * (SPINE_HALF + (HW - RAIL_W - SPINE_HALF) / 2)
        for i in range(BADGE_PER_SIDE):
            xc = x0 + pitch * (i + 0.5)
            poly = [(xc + u * BADGE_W, yc + v * BADGE_W) for u, v in pts]
            w = cq.Workplane("XY").polyline(poly).close().extrude(ext)
            out.append(w.translate((0, 0, -H_EDGE - 5)))
    return out


def words_solid():
    """'COG BIKES' traced from the logo, as cutting tools for both leading faces."""
    d = _logo_data()
    cap, depth = WORDS_CAP, WORDS_DEPTH
    tool_h = depth + 1.0
    letters = None
    for s in d["words"]:
        sol = cq.Workplane("XY").polyline([(u * cap, v * cap) for u, v in s["outer"]]).close().extrude(tool_h)
        for h in s["holes"]:
            sol = sol.cut(cq.Workplane("XY").polyline([(u * cap, v * cap) for u, v in h]).close().extrude(tool_h))
        letters = sol if letters is None else letters.union(sol)
    xc = (L - INBOARD_CHAMFER + 0) / 2 + INBOARD_CHAMFER / 2   # centre of the flat face
    # front face (+Y): viewer looks along -Y, their right is -X -> mirror u
    front = (letters.mirror("YZ").rotate((0, 0, 0), (1, 0, 0), 90)
             .translate((xc, HW + 1.0, 0)))
    # back face (-Y): viewer looks along +Y, their right is +X
    back = (letters.rotate((0, 0, 0), (1, 0, 0), 90).mirror("XZ")
            .translate((xc, -HW - 1.0, 0)))
    return front.union(back)


def cut_windows(body):
    if WINDOW_STYLE == "badge":
        for w in badge_windows():
            body = body.cut(w)
        return body
    if WINDOW_STYLE == "logo":
        for w in logo_windows():
            body = body.cut(w)
        return body
    for pts in window_profiles():
        prism = (
            cq.Workplane("XY")
            .polyline(pts)
            .close()
            .extrude(2 * H_EDGE + 10)
            .translate((0, 0, -H_EDGE - 5))
        )
        body = body.cut(prism)
    return body


# ------------------------------------------------------------------ barrel & bore
def barrel():
    return (
        cq.Workplane("YZ").circle(BARREL_OD / 2).extrude(L)
    )


def bore_solid(cap_recess=True):
    """Revolved bore stack about the X axis. Steps that would face 'down' when
    printed axle-vertical (inboard end on the bed) are 45 deg cones."""
    k = BORE_COMP / 2.0
    r_seal = SEAL_CB_D / 2 + k
    r_bush = BUSHING_OD / 2 + k
    r_mid = MID_BORE_D / 2 + k
    r_sh = BEARING_SHOULDER_D / 2 + k
    r_brg = BEARING_OD / 2 + k
    r_nut = NUT_CB_D / 2 + k
    r_cap = CAP_FLANGE_D / 2 + 0.2

    x_seal = SEAL_CB_DEPTH
    x_bush = x_seal + BUSHING_LEN
    x_brg1 = AXLE_SEAT_LEN - BEARING_W          # inboard face of bearing
    x_sh0 = x_brg1 - BEARING_SHOULDER_LEN       # start of shoulder land

    pts = [(-1, 0), (-1, r_seal), (x_seal, r_seal),
           # seal counterbore -> bushing bore: narrowing upward = 45 deg cone
           (x_seal + (r_seal - r_bush), r_bush),
           (x_bush, r_bush),
           # bushing seat -> mid bore: 45 deg cone (bushing bottoms on it)
           (x_bush + (r_bush - r_mid), r_mid),
           (x_sh0 - (r_mid - r_sh), r_mid),
           (x_sh0, r_sh),
           (x_brg1, r_sh),
           # bearing seat: flat floor (faces up in print) - bearing bottoms here
           (x_brg1, r_brg),
           (AXLE_SEAT_LEN, r_brg),
           (AXLE_SEAT_LEN, r_nut),
           ]
    if cap_recess:
        x_rec = L - CAP_FLANGE_T
        pts += [(x_rec, r_nut), (x_rec, r_cap), (L + 1, r_cap)]
    else:
        pts += [(L + 1, r_nut)]
    pts += [(L + 1, 0)]
    # revolve profile drawn in the XY plane (Y = radius) about the X axis
    prof = cq.Workplane("XY").polyline(pts).close()
    return prof.revolve(360, (0, 0, 0), (1, 0, 0))


# ------------------------------------------------------------------ pins
def pin(x, y, top=True):
    zb = surf_z(y) - PIN_EMBED
    h = PIN_HEIGHT + PIN_EMBED
    b, t = PIN_BASE_DIAG / 2, PIN_TIP_DIAG / 2
    base = [(b, 0), (0, b), (-b, 0), (0, -b)]
    tip = [(t, 0), (0, t), (-t, 0), (0, -t)]
    p = (
        cq.Workplane("XY")
        .polyline(base).close()
        .workplane(offset=h)
        .polyline(tip).close()
        .loft(ruled=True)
    )
    p = p.translate((x, y, zb))
    if not top:
        p = p.mirror("XY")
    return p


def pins():
    out = None
    for (x, y) in PIN_XY:
        for top in (True, False):
            p = pin(x, y, top)
            out = p if out is None else out.union(p)
    return out


# ------------------------------------------------------------------ body
def make_body():
    b = outline()
    b = b.union(barrel())
    b = concave_cut(b)
    b = lead_edge_bevels(b)
    b = cut_windows(b)
    # restore the solid spine through window area (windows never cut the spine)
    b = b.union(pins())
    if WORDS:
        b = b.cut(words_solid())
    b = b.cut(bore_solid(CAP_RECESS))
    return b


def make_endcap():
    cap = cq.Workplane("XY").circle(CAP_FLANGE_D / 2).extrude(CAP_FLANGE_T)
    plug = (cq.Workplane("XY").workplane(offset=CAP_FLANGE_T)
            .circle(CAP_OD / 2).circle(CAP_OD / 2 - 1.6).extrude(CAP_LEN))
    cap = cap.union(plug)
    # 6 crush ribs
    for i in range(6):
        a = i * 60
        rib = (cq.Workplane("XY").workplane(offset=CAP_FLANGE_T + 0.8)
               .center((CAP_OD / 2) * math.cos(math.radians(a)),
                       (CAP_OD / 2) * math.sin(math.radians(a)))
               .circle((CAP_RIB_OD - CAP_OD) / 2 + 0.4)
               .extrude(CAP_LEN - 1.6))
        cap = cap.union(rib)
    # pry slot in flange
    slot = cq.Workplane("XY").center(CAP_FLANGE_D / 2, 0).rect(2.0, 2.0).extrude(CAP_FLANGE_T)
    cap = cap.cut(slot)
    # chamfer lead-in on plug end
    cap = cap.faces(">Z").edges().chamfer(0.4)
    return cap


def make_fit_barrel():
    tube = cq.Workplane("YZ").circle(NUT_CB_D / 2 + 2.0).extrude(L)
    return tube.cut(bore_solid(CAP_RECESS))


# ------------------------------------------------------------------ reference hardware
def ref_hardware():
    """Simplified REFERENCE envelopes of the Chester axle stack - not for manufacture."""
    bush = (cq.Workplane("YZ").circle(BUSHING_OD / 2).circle(BUSHING_OD / 2 - 1.0)
            .extrude(BUSHING_LEN).translate((SEAL_CB_DEPTH, 0, 0)))
    brg = (cq.Workplane("YZ").circle(BEARING_OD / 2).circle(3.0)
           .extrude(BEARING_W).translate((AXLE_SEAT_LEN - BEARING_W, 0, 0)))
    # stepped spindle envelope: thread, wrench/shoulder, body, journal
    sp = cq.Workplane("YZ").circle(14.29 / 2).extrude(-14).translate((-4, 0, 0))     # 9/16" thread
    sp = sp.union(cq.Workplane("YZ").circle(10).extrude(-4))                          # shoulder
    sp = sp.union(cq.Workplane("YZ").circle(BUSHING_OD / 2 - 1.0).extrude(SEAL_CB_DEPTH + BUSHING_LEN))
    taper = (cq.Workplane("YZ").workplane(offset=SEAL_CB_DEPTH + BUSHING_LEN)
             .circle(BUSHING_OD / 2 - 1.0).workplane(offset=AXLE_SEAT_LEN - BEARING_W - 6 - SEAL_CB_DEPTH - BUSHING_LEN)
             .circle(4.0).loft())
    sp = sp.union(taper)
    sp = sp.union(cq.Workplane("YZ").workplane(offset=AXLE_SEAT_LEN - BEARING_W - 6)
                  .circle(3.0).extrude(6 + BEARING_W + 6))
    return bush, brg, sp


# ------------------------------------------------------------------ print orientation
def to_print_orientation(shape):
    """Recommended: axle vertical, INBOARD face on the bed.
    Use-frame +X (outboard) becomes print +Z."""
    s = shape.rotate((0, 0, 0), (0, 1, 0), -90)   # +X -> +Z
    bb = s.val().BoundingBox()
    return s.translate((-bb.center.x, -bb.center.y, -bb.zmin))


def main():
    body = make_body()
    cap = make_endcap()
    fit = make_fit_barrel()

    cq.exporters.export(body, os.path.join(CAD, "CoG_Flat_Pedal_nylon_v1_Body.step"))
    cq.exporters.export(cap, os.path.join(CAD, "CoG_Flat_Pedal_nylon_v1_EndCap.step"))
    cq.exporters.export(fit, os.path.join(CAD, "CoG_Flat_Pedal_nylon_v1_FitBarrel.step"))

    bush, brg, sp = ref_hardware()
    asm = (cq.Assembly(name="CoG_Flat_Pedal_nylon_v1_assembly")
           .add(body, name="body_PRINTED", color=cq.Color(0.15, 0.15, 0.17))
           .add(cap.rotate((0, 0, 0), (0, 1, 0), -90).translate((L, 0, 0)),
                name="endcap_PRINTED", color=cq.Color(0.5, 0.2, 0.7))
           .add(bush, name="REF_bushing_RaceFace_941-00-003", color=cq.Color(0.8, 0.6, 0.2))
           .add(brg, name="REF_bearing_RaceFace_941-00-003", color=cq.Color(0.7, 0.7, 0.75))
           .add(sp, name="REF_axle_RaceFace_941-00-002", color=cq.Color(0.55, 0.55, 0.6)))
    asm.save(os.path.join(CAD, "CoG_Flat_Pedal_nylon_v1_assembly.step"))

    # print-oriented meshes
    cq.exporters.export(to_print_orientation(body), os.path.join(PRINT, "CoG_Flat_Pedal_Body_print_x2.stl"),
                        tolerance=0.01, angularTolerance=0.1)
    cq.exporters.export(cap, os.path.join(PRINT, "CoG_Flat_Pedal_EndCap_print_x2.stl"), tolerance=0.01, angularTolerance=0.1)
    fit_p = to_print_orientation(fit)
    cq.exporters.export(fit_p, os.path.join(PRINT, "CoG_Flat_Pedal_FitBarrel_print.stl"), tolerance=0.01, angularTolerance=0.1)

    v = body.val()
    vol = v.Volume() / 1000.0
    bb = v.BoundingBox()
    print(f"body valid={v.isValid()} solids={len(body.solids().vals())} volume={vol:.1f} cm3 "
          f"mass~{vol * DENSITY:.0f} g (100% solid) bbox={bb.xlen:.1f}x{bb.ylen:.1f}x{bb.zlen:.1f}")
    print(f"edge thickness {2*H_EDGE:.1f}  centre {T_CENTRE:.1f}  with pins {2*(H_EDGE+PIN_HEIGHT):.1f}")
    print(f"cap valid={cap.val().isValid()}  fit-barrel valid={fit.val().isValid()}")


if __name__ == "__main__":
    main()
