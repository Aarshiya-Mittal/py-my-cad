import cadquery as cq
thickness = 0.5
width = 2.0
result = cq.Workplane("front").box(width, width, thickness).faces(">Z").hole(thickness)
from cadquery import vis 
vis.show(result)
