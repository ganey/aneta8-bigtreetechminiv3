# Front plate for the Ender 3 (CY3016) hotend and shroud on salfter's carriage. Needs manifold3d and numpy.
# Design coords: y = lateral (negative = left seen from the front), z = height above nozzle tip,
# t = thickness from the carriage plate face. STL: X = y, Y = z, Z = t (carriage face on the bed).
import struct, sys, numpy as np, manifold3d as m
T, STAND = 5.0, 3.0                      # plate thickness, hotend/shroud standoff
HS = [(-7, 47.5), (7, 47.5)]             # heatsink screws
TOP, LEFT = (-11.9, 58.5), (-29.7, 39.4) # shroud ears

def cyl(p, d, h, z0, n=60):
    return m.Manifold.cylinder(h, d/2, d/2, n).translate([p[0], p[1], z0])
def box(y0, z0, y1, z1, t0, t1):
    return m.Manifold.cube([y1-y0, z1-z0, t1-t0]).translate([y0, z0, t0])
def slot(p, q, d, h, z0, n=60):
    return m.Manifold.batch_hull([cyl(p, d, h, z0, n), cyl(q, d, h, z0, n)])

part = box(-30, 19, 30, 97, 0, T) + slot((-30, 39.4), (-30, 39.4), 14, T, 0)
for p in HS + [TOP, LEFT]:
    part += cyl(p, 9, STAND, T)
for y in (-25, 25):                       # to carriage plate, M3x8, heads recessed
    for z in (24, 92):
        part -= cyl((y, z), 3.4, T, 0) + cyl((y, z), 6.6, 3.2, T-3.2)
u = np.subtract(TOP, LEFT); u = u / np.linalg.norm(u)
left = [tuple(np.array(LEFT) + s*u) for s in (-1.0, 1.0)]  # slotted 2 mm total
holes = [(p, p) for p in HS + [TOP]] + [tuple(left)]
for p, q in holes:                        # M3 through, nut trap in the back face
    part -= slot(p, q, 3.5, T+STAND, 0) + slot(p, q, 6.6, 2.7, 0, 6)
for y in (8, 14):                         # cable tie slots
    part -= box(y, 86, y+2.5, 91, 0, T)

assert part.status() == m.Error.NoError and len(part.decompose()) == 1
mesh = part.to_mesh()
pts, f = np.array(mesh.vert_properties)[:, :3], np.array(mesh.tri_verts)
with open(sys.argv[1], "wb") as out:
    out.write(bytes(80) + struct.pack("<I", len(f)))
    for tri in f:
        out.write(struct.pack("<12fH", 0, 0, 0, *pts[tri].ravel(), 0))
print("ok", np.round(part.bounding_box(), 1))
