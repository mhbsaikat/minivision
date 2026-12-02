from preprocessing import (direct_resize, crop_center, letterbox_resize, preprocess)
import cv2
import numpy as np

camera = cv2.VideoCapture(0)
success, frame = camera.read()
if not success:
    print("Failed to capture image")
    exit()
camera.release()


output = preprocess(frame)

print("\nUnified preprocessing test")
print("Shape:", output.shape)
print("Data type:", output.dtype)
print("Memory:", output.nbytes)




landscape = frame
portrait = cv2.rotate(frame, cv2.ROTATE_90_CLOCKWISE)
square = frame[:, 80:560]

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



## verification of center crop content
expected = direct_resize(frame, size=(128, 96))
actual = crop_center(frame, size=(128, 96))

assert np.array_equal(expected, actual)

print("Center crop content test passed!")