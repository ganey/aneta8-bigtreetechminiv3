# An 8 mm slice of the upper bearing housing, to check the bore fit before printing the carriage.
import sys, numpy as np, manifold3d as m, struct
src, dst = sys.argv[1:]
d = open(src, "rb").read()
n = struct.unpack_from("<I", d, 80)[0]
tri = np.frombuffer(d, np.dtype([("n", "<3f4"), ("v", "<9f4"), ("a", "<u2")]), n, 84)["v"].reshape(-1, 3)
v, inv = np.unique(np.round(tri, 4), axis=0, return_inverse=True)
part = m.Manifold(m.Mesh(v.astype(np.float32), inv.reshape(-1, 3).astype(np.uint32)))
out = part ^ m.Manifold.cube([8, 26, 26]).translate([83, 120, 0])
print(out.status(), "parts", len(out.decompose()), [round(x, 1) for x in out.bounding_box()])
mesh = out.to_mesh()
pts, f = np.array(mesh.vert_properties)[:, :3], np.array(mesh.tri_verts)
with open(dst, "wb") as fh:
    fh.write(bytes(80) + struct.pack("<I", len(f)))
    for t in f:
        fh.write(struct.pack("<12fH", 0, 0, 0, *pts[t].ravel(), 0))
