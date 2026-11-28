import cv2, time, statistics

camera = cv2.VideoCapture(0)
success, frame = camera.read()
camera.release()
if not success:
    print("Capture failed")
    exit()

resolution = [224, 128, 96, 64, 32]
iteration = 100

print("Original shape", frame.shape)
print("Iterations: ",iteration)

for size in resolution:
    latencies = []
    for _ in range(10):
        gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
        resized = cv2.resize(gray, (size,size), interpolation = cv2.INTER_AREA)
    
    for _ in range(iteration):
        start = time.perf_counter()
        gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
        resized = cv2.resize(gray, (size,size), interpolation = cv2.INTER_AREA)
        end = time.perf_counter()

        latency = (end - start)*1000
        latencies.append(latency)

    mean_latency = statistics.mean(latencies)
    fps = 1000/mean_latency
    print(f"\n--{size} x {size}--")
    print(f"Memory: {resized.nbytes} bytes")
    print(f"Minimum: {min(latencies):.4f} ms")
    print(f"Maximum: {max(latencies):.4f} ms")
    print(f"Mean: {mean_latency:.4f} ms")
    print(f"Median: {statistics.median(latencies):.4f} ms")
    print(f"Std Dev: {statistics.stdev(latencies):.4f} ms")
    print(f"Theoretical FPS: {fps:.2f}")