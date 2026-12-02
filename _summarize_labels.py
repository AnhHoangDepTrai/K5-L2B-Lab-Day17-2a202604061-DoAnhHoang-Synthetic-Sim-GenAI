import json
import re
from collections import Counter
from pathlib import Path

data = json.loads(Path("labels_carla/objects.json").read_text(encoding="utf-8"))
text = Path("report/carla_review.md").read_text(encoding="utf-8")
names = re.findall(r"## \d+\. ([0-9a-f]+\.png)", text)
print("frames", len(names), "json keys", len(data))
all_vis = Counter()
low = []
for n in names:
    objs = data[n]
    vis = [o for o in objs if o["bbox_xywh"]]
    hid = [o for o in objs if not o["bbox_xywh"]]
    cls = Counter(o["class"] for o in objs)
    vis_cls = Counter(o["class"] for o in vis)
    all_vis.update(vis_cls)
    print(f"--- {n} vis={len(vis)} hid={len(hid)} all={dict(cls)} shown={dict(vis_cls)}")
    for o in vis:
        x, y, w, h = o["bbox_xywh"]
        flag = ""
        if o["visibility"] < 0.4 or w < 25 or h < 40:
            flag = " LOW"
            low.append((n, o["instance_id"], o["class"], w, h, round(o["visibility"], 3)))
        print(
            f"  id{o['instance_id']} {o['class']} {w}x{h} vis={o['visibility']:.3f} "
            f"px={o['visible_pixels']} @({x},{y}){flag}"
        )
print("TOTAL visible", dict(all_vis))
print("LOW count", len(low))
