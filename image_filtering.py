import cv2
import numpy as np
from preprocessing import preprocess


camera = cv2.VideoCapture(0)
success, frame = camera.read()

camera.release()

if not success:
    print("Failed to capture image from camera.")
    exit()

gray = preprocess(
    frame,
    size=(96, 96),
    strategy = "center_crop",
    grayscale = True,
    dtype = "uint8",
    normalize = False
)

mean_3 = cv2.blur(gray, (3, 3))
mean_5 = cv2.blur(gray, (5, 5))
mean_7 = cv2.blur(gray, (7, 7))

gaussian_3 =  cv2.GaussianBlur(gray, (3, 3), 0)
gaussian_5 =  cv2.GaussianBlur(gray, (5, 5), 0)
gaussian_7 =  cv2.GaussianBlur(gray, (7, 7), 0)

median_3 = cv2.medianBlur(gray, 3)
median_5 = cv2.medianBlur(gray, 5)
median_7 = cv2.medianBlur(gray, 7)

bilateral_3 = cv2.bilateralFilter(gray, 3, 50, 50)
bilateral_5 = cv2.bilateralFilter(gray, 5, 50, 50)
bilateral_7 = cv2.bilateralFilter(gray, 7, 50, 50)

images = {

    "original": gray,
    "mean 3x3": mean_3,
    "mean 5x5": mean_5,
    "mean 7x7": mean_7,
    "gaussian 3x3": gaussian_3,
    "gaussian 5x5": gaussian_5,
    "gaussian 7x7": gaussian_7,
    "Median 3x3": median_3,
    "Median 5x5": median_5,
    "Median 7x7": median_7,
    "Bilateral d=3": bilateral_3,
    "Bilateral d=5": bilateral_5,
    "Bilateral d=7": bilateral_7
}

for name, image in images.items():
    assert image.shape == gray.shape
    assert image.dtype == gray.dtype
    assert image.nbytes == gray.nbytes

    print("\n Image: ", name)
    print("Shape: ", image.shape)
    print("Data type: ", image.dtype)
    print("Memory: ", image.nbytes, "bytes")
print("\nAll image property tests passed!")

for name, image in images.items():
    display_image = cv2.resize(image, (256, 256), interpolation=cv2.INTER_NEAREST)
    cv2.imshow(name, display_image)
cv2.waitKey(0)
cv2.destroyAllWindows()

