# Shot list — "Computer Vision / AlexNet → Products" explainer

30 individual clips, one per `[VISUAL]` marker in the script.
All rendered with the **handel (raindrop)** library.

- **Format:** H.264 MP4, **1920×1080**, 24 fps
- **Output folder:** `clips/vision/`
- **Source scenes:** `scenes/vision/`
- **Pacing:** each clip animates in, then holds on the final frame so you can trim it to your voiceover.

Re-render any clip after editing its scene:
```bash
handel export scenes/vision/<name>.py --scale 6 --fps 24 --format mp4 --out clips/vision/<name>.mp4
```
Preview live while editing:
```bash
handel preview scenes/vision/<name>.py
```

| # | Script section | `[VISUAL]` marker | Clip | Dur |
|---|----------------|-------------------|------|-----|
| 01 | Cold open | the image and a big oops | `01_gorillas_oops.mp4` | 8s |
| 02 | The Need | 4 trillion stored / 28 billion week / 0 searchable | `02_unsearchable.mp4` | 7s |
| 03 | Threshold | the three of them walking in | `03_imagenet_team.mp4` | 8s |
| 04 | Threshold | two bars: 26.2 and 15.3 | `04_error_bars.mp4` | 7s |
| 05 | Business | the three buckets | `05_three_buckets.mp4` | 7s |
| 06 | Accessibility | Meta Automatic Alt Text | `06_meta_alt_text.mp4` | 8s |
| 07 | Accessibility | Microsoft Seeing AI | `07_seeing_ai.mp4` | 8s |
| 08 | Product gains | rapid montage of 5 products | `08_product_montage.mp4` | 7s |
| 09 | New products | Pinterest visual search | `09_pinterest.mp4` | 8s |
| 10 | New products | John Deere See & Spray | `10_john_deere.mp4` | 8s |
| 11 | Build one | the photo, 224×224 grid overlaid | `11_image_grid.mp4` | 7s |
| 12 | Build one | a 3×3 filter sliding across | `12_conv_filter.mp4` | 8s |
| 13 | Build one | ReLU — negatives flip to zero | `13_relu.mp4` | 7s |
| 14 | Build one | 2×2 pooling — four cells to one | `14_pooling.mp4` | 7s |
| 15 | Build one | the VGG table — smaller + deeper | `15_vgg_table.mp4` | 8s |
| 16 | Build one | flatten → 25,088 → FC layers | `16_flatten.mp4` | 8s |
| 17 | Build one | photo in, "DOG" out | `17_dog_out.mp4` | 7s |
| 18 | Pipeline | the four-operation pipeline | `18_pipeline.mp4` | 8s |
| 19 | Pipeline | segment — where, not what | `19_segment.mp4` | 7s |
| 20 | Pipeline | retrieve — match a catalogue | `20_retrieve.mp4` | 7s |
| 21 | Pipeline | similarity — nearest vectors | `21_similarity.mp4` | 7s |
| 22 | System design | requirements building up | `22_requirements.mp4` | 8s |
| 23 | System design | entities and API | `23_entities_api.mp4` | 8s |
| 24 | System design | the architecture (write / read paths) | `24_architecture.mp4` | 9s |
| 25 | Aha | the three numbers | `25_three_numbers.mp4` | 7s |
| 26 | Aha | the metric groups | `26_metrics.mp4` | 8s |
| 27 | Sacrifice | the three conditions | `27_three_conditions.mp4` | 8s |
| 28 | Sacrifice | roadmap: now / soon / later / much later | `28_roadmap.mp4` | 8s |
| 29 | Final test | the two questions | `29_two_questions.mp4` | 7s |
| 30 | Changed | the closing numbers | `30_status_quo.mp4` | 8s |

## Notes on interpretation
- **01 (gorillas):** rendered as an *abstract reconstruction* — an auto-album tile
  with two neutral, non-literal figures and the wrong label, then an error alert.
  No real photo of real people is reproduced.
- Pixel font is **uppercase-only** and has no `% $ # × ( )` glyphs, so those are
  spelled out (`PCT`, `USD`, `X`, `AND`, etc.) throughout.
- Shared styling/helpers live in `scenes/vision/_kit.py`.
