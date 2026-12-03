from preprocessing import (direct_resize, crop_center, letterbox_resize, preprocess)

import cv2
import numpy as np
import time

camera = cv2.VideoCapture(0)
success, frame = camera.read()
camera.release()
if not success:
    print("Failed to capture image")
    exit()

strategies = ["direct_resize", "center_crop", "letterbox"]
sizes = [
    (64, 64),
    (96, 96),
    (128, 128),
    (128, 96),
    (96, 128)
]
color_modes = [True, False]
data_types = ["uint8", "float16", "float32"]
normalization_modes = [True, False]


passed_tests = 0
valid_tests = 0
expected_errors = 0


for strategy in strategies:
    for size in sizes:
        for grayscale in color_modes:
            for dtype in data_types:
                for normalize in normalization_modes:
                    invalid = dtype == "uint8" and normalize

                    try:
                        output = preprocess(frame, size=size, strategy=strategy, grayscale=grayscale, dtype=dtype, 
                        normalize=normalize)
                    except ValueError as e:
                        if invalid:
                            expected_errors += 1
                            passed_tests += 1
                            continue
                        raise

                    assert not invalid

                    width, height = size
                    channel = 1 if grayscale else 3
                    expected_shape = (height, width) if grayscale else (height, width, channel)
                    expected_memory = (width * height * channel * np.dtype(dtype).itemsize)

                    assert output.shape == expected_shape
                    assert output.dtype == np.dtype(dtype)
                    assert output.nbytes == expected_memory

                    if normalize:
                        assert output.min() >= 0
                        assert output.max() <= 1
                    else:
                        assert output.min() >= 0
                        assert output.max() <= 255

                    valid_tests += 1
                    passed_tests += 1

print("\nIntegration test results")
print("Valid tests passed:", valid_tests)
print("Expected errors:", expected_errors)
print("Total tests passed:", passed_tests)

assert valid_tests == 150
assert expected_errors == 30
assert passed_tests == 180

print("All integration tests passed!")
            

benchmark_configs = {
    "Lightweight": {
        "size": (64, 64),
        "grayscale": True,
        "dtype": "uint8",
        "normalize": False
    },

    "Default": {
        "size": (96, 96),
        "grayscale": True,
        "dtype": "uint8",
        "normalize": False
    },

    "Float16": {
        "size": (96, 96),
        "grayscale": True,
        "dtype": "float16",
        "normalize": True
    },

    "Float32": {
        "size": (96, 96),
        "grayscale": True,
        "dtype": "float32",
        "normalize": True
    },

    "High resolution color": {
        "size": (128, 128),
        "grayscale": False,
        "dtype": "float32",
        "normalize": True
    }
}
print("\nPipeline Performance Benchmark")



# 1st session test
# for name, config in benchmark_configs.items():

#2nd session test
# for name, config in reversed(list(benchmark_configs.items())):

# 3rd session test
for name, config in benchmark_configs.items():
    times = []

    # Warm-up: 10 iterations
    for i in range(10):
        preprocess(frame, **config)

    # Benchmark: 100 iterations
    for i in range(100):
        start = time.perf_counter()
        output = preprocess(frame, **config)
        end = time.perf_counter()

        latency = (end - start) * 1000
        times.append(latency)

    # Calculate performance statistics
    min_latency = np.min(times)
    max_latency = np.max(times)
    mean_latency = np.mean(times)
    median_latency = np.median(times)
    std_latency = np.std(times)

    # Calculate theoretical FPS
    fps = 1000 / mean_latency

    # Calculate output memory
    memory_bytes = output.nbytes
    memory_kib = memory_bytes / 1024

    # Display results
    print("\nConfiguration:", name)
    print("Output shape:", output.shape)
    print("Data type:", output.dtype)
    print("Memory (bytes):", memory_bytes)
    print("Memory (KiB):", memory_kib)

    print(f"Minimum latency: {min_latency:.4f} ms")
    print(f"Maximum latency: {max_latency:.4f} ms")
    print(f"Mean latency: {mean_latency:.4f} ms")
    print(f"Median latency: {median_latency:.4f} ms")
    print(f"Standard deviation: {std_latency:.4f} ms")
    print(f"Theoretical FPS: {fps:.2f}")















