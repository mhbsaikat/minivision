# MiniVision

MiniVision is my personal learning project to explore Embedded Vision AI
and Edge AI.

My goal is to build a lightweight computer vision system that can run
offline on low-power devices with limited memory and processing power.

Currently, I am using my laptop and built-in webcam for development
and testing. Later, I plan to implement it on embedded hardware.

## Technologies

- Python
- OpenCV
- NumPy
- Git and GitHub

## Daily Progress

### Day 1 - Camera and Image Memory

- Captured live video using my laptop webcam.
- Converted color images into grayscale.
- Resized images into different resolutions.
- Compared image memory at different resolutions.

#### Results

| Image | Memory |
|---|---:|
| Original (640 x 480) | 900 KiB |
| Grayscale | 300 KiB |
| 224 x 224 | 49 KiB |
| 128 x 128 | 16 KiB |
| 96 x 96 | 9 KiB |
| 64 x 64 | 4 KiB |
| 32 x 32 | 1 KiB |

I learned how grayscale conversion and resizing can reduce
image memory. A 96 x 96 grayscale image requires 99% less
pixel memory than the original color image.

### Day 2 - Performance and Optimization

- Learned about latency, FPS and performance measurement.
- Created an automated benchmarking program.
- Measured preprocessing time at different resolutions.
- Compared two different preprocessing pipelines.
- Checked pixel differences between both pipelines.

#### Preprocessing Results

| Resolution | Average Latency |
|---|---:|
| 224 x 224 | 1.7179 ms |
| 128 x 128 | 1.2274 ms |
| 96 x 96 | 1.2341 ms |
| 64 x 64 | 1.2167 ms |
| 32 x 32 | 0.3846 ms |

#### Pipeline Comparison (96 x 96)

- Pipeline A: Grayscale -> Resize
- Pipeline B: Resize -> Grayscale

| Metric | Pipeline A | Pipeline B |
|---|---:|---:|
| Average latency | 1.2661 ms | 1.2177 ms |
| Intermediate buffer | 300 KiB | 27 KiB |
| Output memory | 9 KiB | 9 KiB |

Pipeline B reduced intermediate image buffer size by 91%.

Both output images were almost identical for the tested image.
The maximum pixel difference was only 1.

I learned that reducing image memory does not always reduce
processing time by the same amount. Performance should be
measured instead of assumed.


### Day 3 - Image Representation and Numerical Precision

- Learned how images are stored as numerical arrays.
- Explored pixels, channels and NumPy image properties.
- Compared memory usage of different data types.
- Learned pixel normalization.
- Tested image recovery using float16 and float32.

#### Data Type Comparison (96 x 96 Grayscale)

| Data Type | Memory |
|---|---:|
| uint8 | 9 KiB |
| uint16 | 18 KiB |
| float16 | 18 KiB |
| float32 | 36 KiB |
| float64 | 72 KiB |

#### Pixel Recovery Results

| Method | Tested Values | Errors |
|---|---:|---:|
| Float32 with truncation | 256 | 0 |
| Float32 with rounding | 256 | 0 |
| Float16 with rounding | 256 | 0 |

Float16 used 50% less memory than float32 and recovered
all original pixel values in this experiment.

I learned that data type selection affects memory usage
and numerical precision. I also learned the difference
between data type conversion and normalization.



### Day 4 - Image Cropping and ROI Optimization

- Learned image coordinates, cropping and Region of Interest (ROI).
- Explored NumPy slicing, views and copies.
- Learned aspect ratio and image distortion.
- Implemented direct resize, center crop and letterbox resizing.
- Compared preprocessing performance using three benchmark sessions.

#### Resizing Strategy Comparison

| Method | Preserves Proportions | Preserves Full Scene |
|---|---|---|
| Direct Resize | No | Yes |
| Center Crop | Yes | No |
| Letterbox | Yes | Yes |

#### Benchmark Results (96 x 96 Grayscale)

| Method | Mean Latency | Estimated FPS | Memory |
|---|---:|---:|---:|
| Direct Resize | 1.1099 ms | 901 | 9 KiB |
| Center Crop | 0.4975 ms | 2010 | 9 KiB |
| Letterbox | 1.1985 ms | 834 | 9 KiB |

Each method was tested 300 times across three sessions with different execution orders.

Center cropping reduced preprocessing latency by approximately 55% compared to direct resizing.

I learned that different preprocessing methods can have different processing costs even when their output size and memory usage are the same.

These results were measured on a laptop. Embedded performance and recognition accuracy are not tested yet.


## Files Details

| File | Purpose |
|---|---|
| camera.py | Live camera capture |
| optimization.py | Image memory comparison |
| benchmark.py | Basic performance measurement |
| vision_benchmark.py | Image preprocessing benchmark |
| pipeline_comparison.py | Compare preprocessing pipelines |
| quality_comparison.py | Compare pixel differences |
| image_representation.py | Explore image properties |
| dtype_comparison.py | Compare data type memory usage |
| normalization.py | Explore pixel normalization |
| precision_comparison.py | Test numerical precision and pixel recovery |
| image_cropping.py | Explore image cropping and ROI |
| aspect_ratio.py | Explore aspect ratio and distortion |
| resize_strategies.py | Compare image resizing methods |
| roi_benchmark.py | Benchmark ROI and resizing performance |

## How to Run

Install the required libraries:

    pip install -r requirements.txt

Run the camera:

    python camera.py

## Current Limitations

- All experiments are performed on my laptop.
- Memory results represent image buffers, not total RAM usage.
- Actual embedded performance, power consumption and AI
  recognition accuracy are not tested yet.

## Future Plans

- Learn image processing and numerical precision.
- Build a lightweight object recognition model.
- Optimize the model for limited memory and processing power.
- Run inference completely offline.
- Deploy and test on embedded hardware.

## Project Status

Currently learning and developing.

This repository will be updated as I continue working
on the project.

