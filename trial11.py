import cadquery as cq
from cadquery.vis import show_object
result = cq.Workplane("XY" ).lineTo(2,0).lineTo(2,1).threePointArc((1,1.5),(0,1)).close().extrude(0.25)
show_object(result)
