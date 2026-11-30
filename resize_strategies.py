import cv2
import numpy as np

camera = cv2.VideoCapture(0)
success, frame = camera.read()
camera.release()
if not success:
    print("Failed to capture image")
    exit()

# method A: Resized directly

resized_a = cv2.resize(frame, (96, 96), interpolation=cv2.INTER_AREA)

# method B: Center crop and resize
height, width = frame.shape[:2]
crop_size = min(width, height)
start_x = width - crop_size // 2
start_y = height - crop_size // 2
cropped = frame[start_y:start_y + crop_size, start_x:start_x + crop_size]
center_crop = cv2.resize(cropped, (96, 96), interpolation=cv2.INTER_AREA)

# method C: Letterbox,(Resize while preserving aspect ratio, then add padding to create a square.)
aspect_ratio = width / height
s = int(96 / aspect_ratio)
resized_with_aspect_ratio = cv2.resize(frame, (96, s), interpolation=cv2.INTER_AREA)

missing_height = 96 - s
top_padding = missing_height // 2
bottom_padding = missing_height - top_padding
letterbox = cv2.copyMakeBorder(resized_with_aspect_ratio, top_padding, bottom_padding, 0, 0, cv2.BORDER_CONSTANT, value=[0, 0, 0])

# Print the shape, aspect ratio and memory usage of all three outputs.
print("Original Image shape: ", frame.shape)
print("Original Image aspect ratio: ", width / height)
print("Original image memory usage: ", frame.nbytes)

print("Resized Image A shape: ", resized_a.shape)
print("Resized Image A aspect ratio: ", resized_a.shape[1] / resized_a.shape[0])
print("Resized Image A memory usage: ", resized_a.nbytes)

print("Center Crop Image B shape: ", center_crop.shape)
print("Center Crop Image B aspect ratio: ", center_crop.shape[1] / center_crop.shape[0])
print("Center Crop Image B memory usage: ", center_crop.nbytes)

print("Letterbox Image C shape: ", letterbox.shape)
print("Letterbox Image C aspect ratio: ", letterbox.shape[1] / letterbox.shape[0])
print("Letterbox Image C memory usage: ", letterbox.nbytes)


# Display the original image and all three processed images.
cv2.imshow("Original Image", frame)
cv2.imshow("Resized Image A (96x96)", resized_a)    
cv2.imshow("Center Crop Image B (96x96)", center_crop)
cv2.imshow("Letterbox Image C (96x96)", letterbox)
cv2.waitKey(0)
cv2.destroyAllWindows()