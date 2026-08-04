"""[VISUAL] draw the boxes as I name them - the system architecture (two paths)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *

scene = base_scene("24_architecture", duration=9.0)

title = hide(ctext("THE SKELETON", 10, scale=1, color="accent"))
scene.add(title)
scene.at(0.2, FadeIn(title, duration=0.5))

bw, bh, gap = 44, 28, 6
total = bw * 6 + gap * 5
x0 = (W - total) // 2


def lane(y, labels, col, start_t, lane_label, lane_col):
    ll = hide(text(lane_label, 6, y - 12, scale=1, color=lane_col))
    scene.add(ll)
    scene.at(start_t - 0.3, FadeIn(ll, duration=0.4))
    boxes = []
    for i, lbl in enumerate(labels):
        x = x0 + i * (bw + gap)
        b = hide(Box(x=x, y=y, w=bw, h=bh, label=lbl, color=col, text_color="white"))
        scene.add(b)
        boxes.append(b)
        scene.at(start_t + i * 0.5, FadeIn(b, duration=0.35))
        if i > 0:
            c = hide(Connector(boxes[i - 1], b, color="muted", head_size=4))
            scene.add(c)
            scene.at(start_t + 0.2 + i * 0.5, FadeIn(c, duration=0.25))
    return boxes


# Write path (upload + index)
lane(54, ["CLIENT", "API", "STORE", "QUEUE", "ENCODE", "INDEX"],
     "teal", 1.0, "WRITE PATH", "gold")

# Read path (query)
lane(116, ["QUERY", "ENCODE", "ANN", "FILTER", "RERANK", "RESULT"],
     "purple", 4.4, "READ PATH", "gold")

foot = hide(ctext("INDEXING IS ASYNC - NEVER WAIT ON A GPU TO UPLOAD", 156, scale=1, color="muted"))
scene.add(foot)
scene.at(7.6, FadeIn(foot, duration=0.6))
