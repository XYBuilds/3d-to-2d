# Numbered game animation frames

Open [Amber Koi](koi/koi.blend) or [Luna Moth](moth/moth.blend) in Blender and play frames 1–8. The fish swims across the frame and turns its tail. The moth crosses the frame while folding its wings. Both editable scenes use self-authored meshes and materials.

![Koi and moth at frames 1, 3, 6 and 8 on a pale background](comparison.png)

| Scene | Output | What to inspect |
| --- | --- | --- |
| Amber Koi | [Opaque frame 1](koi/opaque/koi-0001.png) · [frame 8](koi/opaque/koi-0008.png) | The dark background belongs to the RGB image. |
| Amber Koi | [Cutout frame 1](koi/cutout/koi-0001.png) · [frame 8](koi/cutout/koi-0008.png) | The same camera and animation render with transparent film and RGBA. Put either frame over a colored background to inspect the silhouette. |
| Luna Moth | [Cutout frame 1](moth/cutout/moth-0001.png) · [frame 8](moth/cutout/moth-0008.png) | The same export settings produce a usable transparent sequence for a second animated object. |

Each folder contains eight consecutive PNGs. Both cameras render a 320 × 240 image at 50%, giving a 160 × 120 output with square pixels. Playback is 24 fps, the frame step is one, the PNG depth is 8 bits per channel, and compression is 15%. All 24 files were reopened. Checks covered PNG structure, actual dimensions and channel mode, distinct frame contents, and complete silhouettes. Alpha ranges from 0 to 255 in every cutout. The measured center of each cutout advances from left to right in filename order. [Validation measurements](checks.json)
