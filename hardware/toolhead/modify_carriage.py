# CR Touch (ALT04) changes to salfter's carriage_plate.stl. Needs manifold3d and numpy.
# STL frame: X = 110 + source y, Y = source z + 52, Z = 14.5 - source x
import struct, sys, numpy as np, manifold3d as m
src, dst = sys.argv[1:]
d = open(src, "rb").read()
n = struct.unpack_from("<I", d, 80)[0]
assert len(d) == 84 + 50 * n, "expected a binary STL"
tri = np.frombuffer(d, np.dtype([("n", "<3f4"), ("v", "<9f4"), ("a", "<u2")]), n, 84)["v"].reshape(-1, 3)
v, inv = np.unique(np.round(tri, 4), axis=0, return_inverse=True)
part = m.Manifold(m.Mesh(v.astype(np.float32), inv.reshape(-1, 3).astype(np.uint32)))
assert part.status() == m.Error.NoError and part.volume() > 0, part.status()
# socket slot: 12 mm wide, from 1 mm carriage side of the screw line out through the back edge
slot = m.Manifold.cube([12, 3.4, 8]).translate([104, 95.5, 29.5])
# 45 degree gussets under the screw ears, same 3 mm thickness (they printed in mid-air without)
outline = [[102.5, 24], [117.5, 24]]
for x in (101, 119):
    outline += [[x + 4 * np.cos(a), 30.5 + 4 * np.sin(a)] for a in np.linspace(0, 2 * np.pi, 60)]
hull = m.CrossSection.hull_points(np.array(outline))
# extrude in XZ: rotate(90 about X) maps (x, y, z) to (x, -z, y)
part += hull.extrude(3.0).rotate([90, 0, 0]).translate([0, 98.7, 0])
for x in (101, 119):  # probe screw holes 3.1 -> 3.4 mm clearance
    hole = m.Manifold.cylinder(3.4, 1.7, 1.7, 60).rotate([-90, 0, 0]).translate([x, 95.5, 30.5])
    part -= hole
part -= slot
# X bearing bores: 15.3 -> 15.6 mm, with a flat-topped 45 degree teardrop so overhang droop has room
r, apex = 7.8, 8.4
c = r * np.sin(np.pi / 4)
circle = [[r * np.cos(t), r * np.sin(t)] for t in np.linspace(0, 2 * np.pi, 120, endpoint=False)]
drop = m.CrossSection.hull_points(np.array(circle + [[c - (apex - c), apex], [-(c - (apex - c)), apex]]))
# thicker roof over each bore: it was only 0.75 mm and printed ragged
for y in (87.0, 133.0):
    zone = part ^ m.Manifold.cube([80, 20, 1]).translate([70, y - 10, 21.5])
    xs = []  # X extents of the housings on this rod
    for q in zone.decompose():
        b = q.bounding_box()
        for r in xs:
            if b[0] < r[1] and b[3] > r[0]:
                r[0], r[1] = min(r[0], b[0]), max(r[1], b[3])
                break
        else:
            xs.append([b[0], b[3]])
    arc = [[r_ * np.cos(t), r_ * np.sin(t)] for r_ in [10.35] for t in np.linspace(np.radians(50), np.radians(130), 40)]
    base = [[-6.7, 5.5], [6.7, 5.5]]
    cap = m.CrossSection.hull_points(np.array(arc + base))
    for x0, x1 in xs:
        part += cap.extrude(x1 - x0).rotate([90, 0, 90]).translate([x0, y, 14.5])
    print("roof on rod y=%g:" % y, [(round(x0, 1), round(x1, 1)) for x0, x1 in xs])
for y in (87.0, 133.0):  # extruded along X
    part -= drop.extrude(64).rotate([90, 0, 90]).translate([78, y, 14.5])
mesh = part.to_mesh()
pts, f = np.array(mesh.vert_properties)[:, :3], np.array(mesh.tri_verts)
with open(dst, "wb") as out:
    out.write(bytes(80) + struct.pack("<I", len(f)))
    for t in f:
        out.write(struct.pack("<12fH", 0, 0, 0, *pts[t].ravel(), 0))
