import cadquery as cq
from cadquery.vis import show
from cadquery import exporters

cutter = (cq.Workplane("XY").center(7.6,0).box(2.21, 5.5, 10.23))
main=(cq.Workplane("XY").cylinder(10.23, 14.20).faces(">Z").workplane().hole(14.26))
result=main.cut(cutter)
#show(result)
exporters.export(result, "C:\\Users\\saani\\Downloads\\CadQ\\WS1 Submissions\\shaft_with_key_hole.step")
