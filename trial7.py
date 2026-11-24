import cadquery as cq
from cadquery.vis import show
result=cq.Workplane("front").box(2,2,0.5)
show(result)
