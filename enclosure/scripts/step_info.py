# FreeCAD script: bounding boxes of the solids in the demo board's STEP model (data only)
import sys, json, FreeCAD, Part
path = [a for a in sys.argv if a.endswith(".step")][0]
s = Part.Shape(); s.read(path)
bb = s.BoundBox
out = {"bbox": [bb.XMin, bb.YMin, bb.ZMin, bb.XMax, bb.YMax, bb.ZMax], "solids": []}
for so in s.Solids:
    b = so.BoundBox
    out["solids"].append([round(v, 2) for v in (b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax)])
json.dump(out, open("step_info.json", "w"))
print("STEPINFO", len(s.Solids), [round(v, 2) for v in out["bbox"]])
