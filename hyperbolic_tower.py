import cadquery as cq
from cadquery.vis import show, show_object
from cadquery import exporters


l=45.79
b=42.52
h=5.14
#c1 14.6, 13.98
#c2 10.15, 9.53
#c3 14.04, 13.42
p1=(14.6, 0,0)
p2=(10.15, 0, 32.09)
p3=(14.04, 0, 63.68)

p4=(13.98, 0,0)
p5=(9.53, 0, 32.09)
p6=(13.42, 0, 63.68)

two2_wall = (
    cq.Workplane("XZ")
    .moveTo(p1[0], p1[2]).threePointArc((p2[0], p2[2]), (p3[0], p3[2]))  
)

two3_wall = (
    cq.Workplane("XZ")
    .moveTo(p4[0], p4[2]).threePointArc((p5[0], p5[2]), (p6[0], p6[2]))  
)

surface=(cq.Workplane("XZ").moveTo(p1[0], p1[2]).threePointArc((p2[0], p2[2]), (p3[0], p3[2])) 
          .lineTo(p6[0], p6[2])
          .threePointArc((p5[0], p5[2]), (p4[0], p4[2]))
          .lineTo(p1[0], p1[2]).close().revolve(360, (0, 0, 0), (0, 1, 0)))


mount=(cq.Workplane('XY').box(l,b,h))

assembly = cq.Assembly()
assembly.add(mount, name="box_part")
assembly.add(surface, name="cylinder_part")
'''
cq.vis.show_object(assembly)

show(result)
'''

assembly.export("C:\\Users\\saani\\Downloads\\CadQ\\WS1 Submissions\\hyperbolic_tower.step")
