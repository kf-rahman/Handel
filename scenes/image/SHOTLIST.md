# AlexNet → Real Products — clip shotlist

16 individual animation clips, each visualizing one beat of the script (the
Story Circle applied to the AlexNet / computer-vision-in-production story).
Cut them together in order under your VO. Every clip is a self-contained MP4;
none is longer than ~12s so you can trim/hold to match narration.

Export all:
```bash
for f in scenes/image/[0-9]*.py; do
  handel export "$f" --scale 4 --fps 24 --out "clips/image/$(basename "$f" .py).mp4"
done
```
Preview one: `handel preview scenes/image/07_cnn_pipeline.py`
For compositing over your own background, add `--format prores` (alpha channel).

| # | Clip | Story beat | What you see |
|---|------|-----------|--------------|
| 01 | `01_title` | Cold open | Brain-on-chip logo, title "ALEXNET / TO REAL PRODUCTS" |
| 02 | `02_alexnet_reveal` | Comfort Zone — dramatic AlexNet intro | 2012 ImageNet; error bars 26.2 vs 15.3, "THE BIG DROP" |
| 03 | `03_old_way` | Comfort Zone — the old way of thinking | Photo → hand-written rule boxes → a wobbling "?" |
| 04 | `04_old_way_fails` | Inciting Incident — the Need | A cat photo → OLD SYSTEM → wrong "DOG" + red ✗ (shake) |
| 05 | `05_need_usecases` | Inciting Incident — why we need it | Central "seeing" chip; robotics, self-driving, Face ID, photo search pop in |
| 06 | `06_threshold` | Crossing the Threshold — the Go | Bridge: PIXELS → SEE·MEAN·ACT → VALUE (tech ↔ business) |
| 07 | `07_cnn_pipeline` | Road of Trials — the Search | Photo → shrinking feature-map layers → net → "CAT" ✓ |
| 08 | `08_feature_hierarchy` | Road of Trials — look deeper | 3 panels: EDGES → PARTS → THE CAT |
| 09 | `09_aha_moment` | The Aha / Find | "HUMANS WRITE RULES" ✗ → "THE MODEL LEARNS THEM" ✓ |
| 10 | `10_ab_testing` | The Find — prove it | Traffic splits A/B; engagement bars; "+18 PCT" lift |
| 11 | `11_tradeoff` | The Sacrifice — the Take | Accuracy-vs-cost curve; "GOOD ENOUGH" at the knee |
| 12 | `12_when_to_use` | The Take — pick your battles | Two columns: GO DEEP WHEN ✓ / KEEP IT SIMPLE WHEN ✗ |
| 13 | `13_the_return` | The Final Test — the Return | SAME cat (callback to 04) → NEW MODEL → "CAT" ✓ |
| 14 | `14_three_stages` | New Status Quo — roadmap | V0 → V1 → V3 stages, what to expect in each |
| 15 | `15_products` | Value grounding (research) | Shipped products + hard numbers (Pinterest, Google Lens, Face ID, See+Spray, StyleSnap) |
| 16 | `16_outro` | New Status Quo — the moral | "ONCE YOU SEE IT / YOU CANT GO BACK" + 3 takeaways |

## Continuity notes
- **04 ↔ 13** are a deliberate matched pair (same cat, same layout): 04 fails, 13
  succeeds. Keep the framing consistent in the edit for the payoff.
- The **brain-on-chip** icon recurs (01, 05, 09, 16) as the visual motif for "the
  model." The **cat** is the running example image; the **green ✓ / red ✗** carry
  right vs wrong throughout.
- Palette + icons live in `scenes/shared/img_kit.py` — tweak a colour or a caption
  there / in the scene file and re-export; hot-reload preview updates live.

## Gotchas baked in (if you edit the scenes)
- `Flash(x)` leaves its target **invisible** after it ends — use `FadeIn`/`Pulse`
  for anything that must stay on screen.
- Never pass overshoot easing (`ease_out_back` / `ease_out_bounce`) to `FadeIn` —
  it pushes alpha > 1 and overflows the renderer. It's fine on `MoveTo`.
- To start a drawable hidden for a fade-in, wrap it in `img_kit.hide(...)`.
