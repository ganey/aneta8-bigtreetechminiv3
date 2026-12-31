# Narrow the dovetail groove in salfter's tensioner.stl so it stays on the rail. Needs manifold3d and numpy.
# Carriage rail: 3.0 mm wide at the root, 4.0 mm at 1.0 mm height. Original groove opening: 4.12 mm.
import struct, sys, numpy as np, manifold3d as m
src, dst = sys.argv[1:]
d = open(src, "rb").read()
n = struct.unpack_from("<I", d, 80)[0]
tri = np.frombuffer(d, np.dtype([("n", "<3f4"), ("v", "<9f4"), ("a", "<u2")]), n, 84)["v"].reshape(-1, 3)
v, inv = np.unique(np.round(tri, 4), axis=0, return_inverse=True)
part = m.Manifold(m.Mesh(v.astype(np.float32), inv.reshape(-1, 3).astype(np.uint32)))
top, centre, mouth, depth = 14.8, 132.42, 3.55, 1.1  # flanks widen 1 mm per mm of depth, like the rail
part += m.Manifold.cube([5.4, 20, 1.3]).translate([129.7, 120.7, top - 1.3])
a, b = mouth / 2, (mouth + depth) / 2
# profile in (x, z), extruded along the part's Y
prof = np.array([[-b, -depth], [b, -depth], [a, 0], [a, 0.5], [-a, 0.5], [-a, 0]])
cut = m.CrossSection.hull_points(prof[[0, 1, 2, 5]]).extrude(24).rotate([90, 0, 0]).translate([centre, 142.7, top])
part -= cut
mesh = part.to_mesh()
pts, f = np.array(mesh.vert_properties)[:, :3], np.array(mesh.tri_verts)
with open(dst, "wb") as out:
    out.write(bytes(80) + struct.pack("<I", len(f)))
    for t in f:
        out.write(struct.pack("<12fH", 0, 0, 0, *pts[t].ravel(), 0))
print(part.status(), "parts", len(part.decompose()), [round(x, 2) for x in part.bounding_box()])
for h in (13.75, 14.0, 14.4, 14.79):
    q = sorted(x.bounds() for x in part.slice(h).decompose())
    print(h, "groove %.2f" % (q[1][0] - q[0][2]) if len(q) == 2 else "closed")
