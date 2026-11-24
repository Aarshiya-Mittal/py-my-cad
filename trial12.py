import cadquery as cq
from cadquery.vis import show
result=cq.Workplane("XY").circle(3)
result=result.center(1.5,0).rect(0.5,0.5)
result=result.center(-1.5,1.5).circle(0.25)
result=result.extrude(0.25)
show(result)
