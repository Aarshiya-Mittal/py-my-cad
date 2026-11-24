import cadquery as cq
from cadquery.vis import show

h=60
w=80
t=10
d=22
p=12

result=cq.Workplane('XY').box(h,w,t).faces('>Z').workplane().hole(d).faces('>Z').workplane().rect(h-p, w-p, forConstruction=True).vertices().cboreHole(2.4,4.4,2.1).edges('|Z').fillet(10)
show(result)
cq.Workplane.export()
