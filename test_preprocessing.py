from preprocessing import (direct_resize, crop_center, letterbox_resize, preprocess)
import cv2
import numpy as np

camera = cv2.VideoCapture(0)
success, frame = camera.read()
camera.release()
if not success:
    print("Failed to capture image")
    exit()


# Valid input test
output = preprocess(frame)

assert output.shape == (96, 96)
assert output.dtype == np.uint8
assert output.nbytes == 9216

print("\nUnified preprocessing test")
print("Shape:", output.shape)
print("Data type:", output.dtype)
print("Memory:", output.nbytes)
print("Unified preprocessing test passed!")


# Invalid input test
try:
    preprocess(None)
except ValueError as e:
    print("Expected error:", e)
else:
    raise AssertionError("Invalid input was accepted")



invalid_sizes = [
    (0, 96),
    (-64, 96),
    (96,),
    (96.5, 96),
    "96"
]

for size in invalid_sizes:
    try:
        preprocess(frame, size=size)
    except ValueError as e:
        print("Expected error:", e)
    else:
        raise AssertionError("Invalid size was accepted")

invalid_configs = [
    {"dtype": "float64"},
    {"grayscale": "yes"},
    {"normalize": 1},
    {"dtype": "uint8", "normalize": True},
    {"strategy": "random"}
]

for config in invalid_configs:
    try:
        preprocess(frame, **config)
    except ValueError as e:
        print("Expected error:", e)
    else:
        raise AssertionError("Invalid configuration was accepted")





landscape = frame

portrait = cv2.rotate(frame, cv2.ROTATE_90_CLOCKWISE)

h, w = frame.shape[:2]
side = min(h, w)
start_x = (w - side) // 2
start_y = (h - side) // 2

square = frame[
    start_y:start_y + side,
    start_x:start_x + side
]

image = {
    "Landscape": landscape,
    "Portrait": portrait,
    "Square": square
}




pipelines = {
    "Direct Resize": direct_resize,
    "Center Crop": crop_center,
    "Letterbox": letterbox_resize
}

sizes = [
    (64, 64),
    (96, 96),
    (128, 128),
    (128, 96),
    (96, 128)
]
passed_tests = 0
for img_name, img in image.items():
    print("\nImage:", img_name)
    print("Original shape:", img.shape)
    print("Original memory usage:", img.nbytes)

    for name, func in pipelines.items():
        print("\nPipeline:", name)

        for size in sizes:
            resized_frame = func(img, size=size)

            width, height = size

            assert resized_frame.shape == (height, width, 3)
            assert resized_frame.nbytes == width * height * 3
            passed_tests += 1

            print("Size:", size)
            print("Shape:", resized_frame.shape)
            print("Memory:", resized_frame.nbytes)
            print("Test passed!")

print("\nTotal tests passed:", passed_tests)


for img_name, img in image.items():
    for name, func in pipelines.items():
        output = func(img, size=(96, 96))
        cv2.imshow(f"{img_name} - {name}", output)


cv2.waitKey(0)
cv2.destroyAllWindows()



# Verification of center crop content
h, w = frame.shape[:2]

expected = direct_resize(frame, size=(w, h))
actual = crop_center(frame, size=(w, h))

assert np.array_equal(expected, actual)

print("Center crop content test passed!")

