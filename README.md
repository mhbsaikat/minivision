# MiniVision:Embedded Vision AI (basic learning project)
Day-1, 28 November, 2026
## Objective
-- Understand camera acquisition, image representation and memory optimization for resource-constrained vision systems.

## Accomplishments:
* Configured Python virtual environment.
* Installed OpenCV and NumPy.
* Implemented live camera acquisition.
* Converted color images to grayscale.
* Experimented with multiple image resolutions.
* Measured raw image memory requirements.

## Experimental 
### Experimental Results

| Image | Memory (bytes) |
|---|---:|
| Original | 921600 |
| Grayscale | 307200 |
| 224 × 224 | 50176 |
| 128 × 128 | 16384 |
| 96 × 96 | 9216 |
| 64 × 64 | 4096 |
| 32 × 32 | 1024 |

## Key Finding

Reducing a 640 × 480 original color image to a 96 × 96 grayscale image reduces raw image memory consumption by **99%**.