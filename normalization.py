
import cv2
import numpy as np

camera = cv2.VideoCapture(0)
success, frame = camera.read()
camera.release()

if not success:
    print("Failed to capture image")
    exit()

resized = cv2.resize(frame, (96, 96), interpolation=cv2.INTER_AREA)
gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)

# float32_img = gray.astype(np.float32)
# normalized_img = float32_img / 255.0

# print("Data type: ", normalized_img.dtype)
# print("Minimum value: ", normalized_img.min())
# print("Maximum value: ", normalized_img.max())
# print("Center pixel value: ", normalized_img[48, 48])
# print("Total memory: ", normalized_img.nbytes)


images = {
    "Original": gray,
    "Converted": gray.astype(np.float32),
    "Normalized": gray.astype(np.float32) / 255.0
}

for name, img in images.items():
    print(f"\n--- {name} ---")
    print("Data type:", img.dtype)
    print("Minimum value:", np.min(img))
    print("Maximum value:", np.max(img))
    print("Center pixel:", img[48, 48])
    print("Total memory:", img.nbytes)