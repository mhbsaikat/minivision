import cv2
import numpy as np

camera = cv2.VideoCapture(0)
success, frame = camera.read()
camera.release()

if not success:
    print("Failed to capture image")
    exit()

gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
resized = cv2.resize(gray, (96,96), interpolation = cv2.INTER_AREA)

data_types = [
    np.uint8,
    np.uint16,
    np.float16,
    np.float32,
    np.float64
]
# Convert the resulting image into different data types.
# Print the data type, bytes per element and total memory for each.
for dtype in data_types:
    converted_img = resized.astype(dtype)
    print(f"Data Type: {converted_img.dtype}")
    print(f"Bytes per Element: {converted_img.itemsize}")
    print(f"Total Memory: {converted_img.nbytes} bytes")
