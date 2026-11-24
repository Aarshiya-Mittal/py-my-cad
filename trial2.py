import cadquery as cq 
print("CadQuery installed successfully!") 
print("CadQuery version:", cq.version) 
result = cq.Workplane("XY").box(20, 20, 10) 
from cadquery import vis 
vis.show(result)
