import cv2, time, statistics

camera = cv2.VideoCapture(0)
success, frame = camera.read()
camera.release()
if not success:
    print("Capture failed")
    exit()

def direct_resize(frame):
    resized = cv2.resize(frame, (96, 96), interpolation=cv2.INTER_AREA)
    gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
    return gray

def center_crop(frame):
    height, width = frame.shape[:2]
    crop_size = min(width, height)
    x = (width - crop_size) // 2
    y = (height - crop_size) // 2
    cropped = frame[y:y+crop_size, x:x+crop_size]
    resized = cv2.resize(cropped, (96, 96), interpolation=cv2.INTER_AREA)
    gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
    return gray

def letterbox_resize(frame):
    height, width = frame.shape[:2]
    aspect_ratio = width / height
    new_height = int(96 / aspect_ratio)

    resized = cv2.resize(frame, (96, new_height),interpolation=cv2.INTER_AREA)
    gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)

    top_padding = (96 - new_height) // 2
    bottom_padding = 96 - new_height - top_padding

    letterbox = cv2.copyMakeBorder(
        gray,
        top_padding, bottom_padding, 0, 0,
        cv2.BORDER_CONSTANT,
        value=0
    )
    return letterbox

# test-1
# pipeline = {
#     "Direct Resize": direct_resize,
#     "Center Crop": center_crop,
#     "Letterbox Resize": letterbox_resize
# }


# test-2
# pipeline = {
#     "Center Crop": center_crop,
#     "Letterbox Resize": letterbox_resize,
#     "Direct Resize": direct_resize
# }

# test-3
pipeline = {
    "Letterbox Resize": letterbox_resize,
    "Direct Resize": direct_resize,
    "Center Crop": center_crop
}


# Perform 10 warm-up iterations for each pipeline.
# Perform 100 timed iterations for each pipeline.
# Calculate minimum, maximum, mean, median and standard deviation of latency.
# Calculate estimated preprocessing FPS.
# Print final image shape and memory usage.
# Run the experiment three times, changing the pipeline execution order between runs to reduce ordering bias.

iteration = 100
for name, func in pipeline.items():
    print("\nPipeline:", name)
    output = func(frame)

    print("Output shape:", output.shape)
    print("Output memory usage:", output.nbytes)

    for _ in range(10):
        func(frame)

    latencies = []
    for _ in range(iteration):
        start = time.perf_counter()
        output = func(frame)
        end = time.perf_counter()

        latency = (end - start) * 1000
        latencies.append(latency)

    mean_latency = statistics.mean(latencies)
    fps = 1000 / mean_latency
    
    print("Output shape:", output.shape)
    print(f"Memory uses: {output.nbytes} bytes")
    print(f"Mean Latency: {mean_latency}ms")
    print(f"Median latency: {statistics.median(latencies):.4f} ms")
    print(f"Std Dev of latency: {statistics.stdev(latencies):.4f} ms")
    print(f"Theoretical FPS: {fps:.2f}")
    print(f"Minimum: {min(latencies):.4f} ms")
    print(f"Maximum: {max(latencies):.4f} ms")
