import cadquery as cq
from cadquery.vis import show
result=cq.Workplane('XY').circle(2)
result=result.pushPoints([(1.5, 0), (0, 1.5), (-1.5, 0), (0, -1.5)])
result=result.circle(0.25).extrude(0.125)
show(result)
