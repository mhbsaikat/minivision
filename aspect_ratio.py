import cv2
import numpy as np

camera = cv2.VideoCapture(0)
success, frame = camera.read()
camera.release()
if not success:
    print("Failed to capture image")
    exit()

height, width = frame.shape[:2]
aspect_ratio = width / height

print("Original Image shape: ", frame.shape)
print("Original Image aspect ratio: ", aspect_ratio)
print("Original image memory usage: ", frame.nbytes)

resized1 = cv2.resize(frame, (96, 96),interpolation=cv2.INTER_AREA)
height1, width1 = resized1.shape[:2]
aspect_ratio1 = width1 / height1
print("Resized Image 1 shape: ", resized1.shape)
print("Resized Image 1 aspect ratio: ", aspect_ratio1)
print("Resized Image 1 memory usage: ", resized1.nbytes)

resized2 = cv2.resize(frame, (128, 96), interpolation=cv2.INTER_AREA)
height2, width2 = resized2.shape[:2]
aspect_ratio2 = width2 / height2
print("Resized Image 2 shape: ", resized2.shape)
print("Resized Image 2 aspect ratio: ", aspect_ratio2)
print("Resized Image 2 memory usage: ", resized2.nbytes)

resized3 = cv2.resize(frame, (96, 72), interpolation=cv2.INTER_AREA)
height3, width3 = resized3.shape[:2]
aspect_ratio3 = width3 / height3
print("Resized Image 3 shape: ", resized3.shape)
print("Resized Image 3 aspect ratio: ", aspect_ratio3)
print("Resized Image 3 memory usage: ", resized3.nbytes)

# Display all four images and observe the distortion.
cv2.imshow("Original Image", frame)
cv2.imshow("Resized Image 1 (96x96)", resized1)
cv2.imshow("Resized Image 2 (128x96)", resized2)
cv2.imshow("Resized Image 3 (96x72)", resized3)
cv2.waitKey(0)
cv2.destroyAllWindows()
