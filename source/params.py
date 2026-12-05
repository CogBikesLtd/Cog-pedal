"""
CoG Flat Pedal - design parameters (all dimensions in mm).
Copyright (c) 2026 COG BIKES LIMITED (Company No. 15953214). CERN-OHL-P-2.0 - see LICENSE and NOTICE.md.

Coordinate frame (in-use):
    X = along the axle, X=0 at the INBOARD (crank-side) face, +X outboard
    Y = fore-aft (leading edge at +Y and -Y; body is symmetric)
    Z = normal to the platform (both faces are riding faces)

Hardware: Race Face Chester (MY24 / 2024+) spares
    941-00-002  Pedal Axle Kit  (axles + nuts)
    941-00-003  Pedal Rebuild Kit (bushings, bearings, seals, caps)

!!! IMPORTANT !!!
Race Face do not publish internal dimensions for the Chester axle stack.
Every value in the HARDWARE section below is an ENGINEERING ESTIMATE.
Measure your kit with calipers (see docs/MEASURE_YOUR_KIT.md), update the
values here, re-run build.py, and print the fit-test barrel before you
commit to a full body print.
"""

# ---------------------------------------------------------------- PLATFORM
BODY_LEN = 112.0          # along axle (X)          generic DH large: 110-115
BODY_WID = 108.0          # fore-aft (Y)            generic DH large: 101-110
T_CENTRE = 18.0           # thickness at axle centreline
CONCAVE = 1.5             # depth of concave per face (fore-aft cylindrical)
# -> edge thickness = T_CENTRE + 2*CONCAVE = 21 mm (before pins)

INBOARD_CHAMFER = 10.0    # 45 deg chamfer on inboard corners (prints on bed side)
OUTBOARD_RADIUS = 10.0    # radius on outboard corners
LEAD_EDGE_CHAMFER = 3.0   # 45 deg rock-strike bevel on leading/trailing edges, both faces

# ---------------------------------------------------------------- FRAME / WINDOWS
SPINE_HALF = 11.0         # half-width of solid material around the axle barrel
RAIL_W = 10.0             # leading/trailing edge rail width
END_RAIL_W = 9.0          # inboard/outboard end rail width
RIB_W = 7.0               # cross rib width
N_RIBS = 2                # cross ribs per side of the spine (3 windows per side)

# Window style:
#   "badge"    - cookie-cutter outline of the CoG Bikes badge, 3 per side (rev 3, default)
#   "logo"     - stylised planet + ring lobes (rev 2)
#   "pentagon" - pentagon windows with cross-ribs (rev 1)
WINDOW_STYLE = "badge"
BADGE_W = 28.0            # badge window width (ring tip to ring tip, along the axle)
BADGE_PER_SIDE = 3        # badges each side of the spine (6 in total)

# Wording on the leading/trailing faces, traced from the logo artwork
# (source/extract_logo.py -> source/logo_outlines.json). Engraved, so rock strikes
# don't knock it off. Reads correctly from in front of each face.
WORDS = True
WORDS_CAP = 12.5          # letter height; the flat face between the bevels is 15 mm
WORDS_DEPTH = 0.8         # engraving depth

# --- rev 2 "logo" style parameters
# Logo windows - one planet-and-ring per side of the spine.
# The ring is held to <= 45 deg from the axle (and the lobe tips kept sharp)
# so every window still prints without support when the body is axle-vertical.
LOGO_X = 56.0             # planet centre along the axle
LOGO_TILT = 25.0          # ring angle from the axle, deg (logo is ~30; 25 keeps tips <= 45 deg)
PLANET_R = 11.5           # planet window radius
RING_BAND_W = 4.0         # solid band across the planet (the ring passing in front)
PLANET_RIM = 3.5          # solid rim between planet window and ring lobes
LOBE_LEN = 20.0           # length of each ring lobe
LOBE_HALF_W = 3.5         # half-width of each lobe at its widest

# ---------------------------------------------------------------- PINS (printed, integral)
# Diamond section: vertices point along +/-X and +/-Y so that when the body is
# printed axle-vertical every down-facing pin face is at 45 deg (no supports).
PIN_HEIGHT = 4.0          # above local surface
PIN_BASE_DIAG = 6.0       # diagonal of diamond at root
PIN_TIP_DIAG = 3.6        # diagonal of diamond at tip
PIN_EMBED = 1.0           # how far the pin root is sunk into the body
# pin (x, y) positions - mirrored to both faces
PIN_XY = [
    (14, 48), (40, 48), (70, 48), (98, 48),
    (14, -48), (40, -48), (70, -48), (98, -48),
    (107.5, 27), (107.5, -27),
]

# ---------------------------------------------------------------- HARDWARE (ESTIMATES - MEASURE!)
BORE_COMP = 0.00          # added to every bore diameter; tune from the fit-test print

SEAL_CB_D = 15.5          # inboard counterbore for axle seal
SEAL_CB_DEPTH = 2.5

BUSHING_OD = 14.0         # DU bushing outer diameter (press fit)
BUSHING_LEN = 16.0        # DU bushing length

MID_BORE_D = 12.5         # clearance for the axle's inboard diameter between bushing and bearing

BEARING_OD = 13.0         # outboard cartridge bearing OD  (estimate: 6x13x5 class)
BEARING_W = 5.0           # bearing width
BEARING_SHOULDER_D = 10.0 # bore under the bearing outer race (must be > inner race OD)
BEARING_SHOULDER_LEN = 2.0

AXLE_SEAT_LEN = 95.0      # inboard face -> outboard face of the bearing (sets axle fit!)

NUT_CB_D = 13.5           # outboard counterbore: nut + 8 mm deep socket access
# counterbore runs from bearing face to BODY_LEN; closed with printed end cap

BARREL_OD = 19.0          # solid barrel round the bore (merged into spine)

# ---------------------------------------------------------------- END CAP (printed)
CAP_OD = NUT_CB_D - 0.1
CAP_RIB_OD = NUT_CB_D + 0.35   # crush ribs
CAP_LEN = 6.0
CAP_FLANGE_D = NUT_CB_D + 2.0   # sits proud on the end face (no recess)
CAP_FLANGE_T = 1.2
CAP_RECESS = False

# ---------------------------------------------------------------- MATERIAL
DENSITY = 1.06            # g/cm3, PA12 ~1.01, PA6/66 ~1.14, PA-CF ~1.2
