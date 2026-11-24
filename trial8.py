import cadquery as cq
from cadquery.vis import show
l = 80.0
h = 60.0
t = 10.0
d = 22.0
result=cq.Workplane("XY").box(l, h, t).faces('>Z').workplane().hole(d)
show(result)
