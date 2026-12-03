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


## Day 5 – Configurable Image Preprocessing Pipeline

Here i developed a reusable and configurable image preprocessing module by combining the concepts learned during the previous four days.

### Work Completed

- Created configurable image preprocessing functions.
- Implemented dynamic direct resizing, center cropping, and letterbox resizing.
- Added support for square and rectangular output resolutions.
- Tested landscape, portrait, and square images.
- Implemented configurable grayscale and color image processing.
- Added support for uint8, float16, and float32 data types.
- Implemented optional image normalization.
- Combined all preprocessing operations into a single `preprocess()` function.
- Added input and configuration validation.
- Performed integration testing and performance benchmarking.

### Preprocessing Pipeline

The unified preprocessing pipeline follows this sequence:

1. Input and configuration validation
2. Image resizing
3. Color conversion
4. Data type conversion
5. Optional normalization
6. Return processed image

### Integration Testing

The preprocessing module was tested using different combinations of resizing strategies, resolutions, color modes, data types, and normalization settings.

| Test category | Results |
|---|---:|
| Valid configurations | 150 |
| Expected invalid configurations | 30 |
| Total configurations tested | 180 |
| Failed tests | 0 |
| Pass rate | 100% |

All 180 integration checks passed in each of the three benchmark sessions.

### Performance Benchmark

Five preprocessing configurations were benchmarked across three sessions. Each configuration used 10 warm-up iterations and 100 timed iterations per session.

The benchmark order was reversed during the second session to reduce execution order bias.

| Configuration | Output memory | Mean latency | Theoretical FPS |
|---|---:|---:|---:|
| Lightweight (64×64, uint8) | 4 KiB | 0.8497 ms | 1,177 |
| Default (96×96, uint8) | 9 KiB | 0.4636 ms | 2,157 |
| Float16 (96×96, normalized) | 18 KiB | 0.6095 ms | 1,641 |
| Float32 (96×96, normalized) | 36 KiB | 0.4832 ms | 2,069 |
| High resolution color (128×128, normalized float32) | 192 KiB | 1.0916 ms | 916 |

A total of 1,500 timed preprocessing executions were performed.

### Key Findings

- Smaller image resolutions do not always provide lower processing latency.
- Float16 uses less memory than Float32 but is not always faster.
- Hardware architecture and software implementation affect processing performance.
- Input validation should be completed before image processing.
- Repeated benchmarking helps produce more reliable performance results.
- Memory consumption and processing speed should be considered together when designing resource-constrained vision systems.

### Selected Default Configuration

Based on the current benchmark results, the following configuration was selected as the provisional default for MiniVision:

| Parameter | Value |
|---|---|
| Resolution | 96×96 |
| Resizing strategy | Center crop |
| Color mode | Grayscale |
| Data type | uint8 |
| Normalization | Disabled |
| Output memory | 9 KiB |
| Average latency | 0.4636 ms |

This configuration provides a good balance between image resolution, output memory, and preprocessing speed.

### Limitations

- All benchmarks were performed on a laptop.
- Memory measurements represent output image buffers, not total system RAM usage.
- Theoretical FPS represents preprocessing throughput, not real-time object recognition performance.
- Integration tests verify output properties and configuration handling, not complete pixel-level correctness.
- Object recognition accuracy, embedded hardware performance, and power consumption have not yet been evaluated.

### Day 5 Outcome

Successfully developed a reusable, configurable, and tested image preprocessing module that will serve as the foundation for future computer vision and AI inference tasks in MiniVision.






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
| preprocessing.py|	Reusable and configurable image preprocessing module |
| test_preprocessing.py	| Resizing, input validation and configuration tests|
| test_color_dtype.py| Color conversion, data type and normalization tests|
| test_pipeline.py	| Integration testing and preprocessing performance benchmarking|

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

**Phase 1 – Camera Pipeline and Image Preprocessing Fundamentals: Completed**

- [x] Day 1 – Camera pipeline and image memory optimization
- [x] Day 2 – Performance benchmarking and preprocessing optimization
- [x] Day 3 – Image representation, normalization, and numerical precision
- [x] Day 4 – ROI cropping and resizing strategies
- [x] Day 5 – Configurable preprocessing pipeline and integration testing

**Next Phase: Classical Computer Vision**

The next phase will focus on image filtering, thresholding, edge detection, contour detection, and basic object recognition using classical computer vision techniques.

MiniVision is currently under active development as a learning project focused on resource-efficient embedded vision and offline Edge AI systems.

