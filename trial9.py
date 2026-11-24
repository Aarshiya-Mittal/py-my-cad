import cadquery as cq
from cadquery.vis import show
result=cq.Workplane('XY').circle(2).rect(0.5,0.75).extrude(0.5)
show(result)
