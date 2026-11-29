import cv2
import numpy as np

camera = cv2.VideoCapture(0)
success, frame = camera.read()
camera.release()

if not success:
    print("Failed to capture image")
    exit()

print("Showing image properties")
print("-------------------------")
print(f"Image shape: {frame.shape}")
print(f"Image dimensions: {frame.ndim}")
print(f"Data type: {frame.dtype}")
print(f"Total elements: {frame.size}")
print(f"Bytes per element: {frame.itemsize}")
print(f"total memory used: {frame.nbytes} bytes")
print(f"Minimum value:  {np.min(frame)}")
print(f"Maximum value:  {np.max(frame)}")

print("\n Pixel Inception")
print("-----------------")
print("Top left pixel: ", frame[0,0])
print("Center pixel: ",frame[240, 320])

print("Blue: ", frame[240, 320, 0])
print("Green: ", frame[240, 320, 1])
print("Red: ", frame[240, 320, 2])