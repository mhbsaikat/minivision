import cv2
import numpy as np

from preprocessing import (crop_center, convert_color, convert_datatype, normalize_image)

camera = cv2.VideoCapture(0)
success, frame = camera.read()
if not success:
    print("Failed to capture image")
    exit()
camera.release()


color_modes = [True, False]
data_types = ["uint8", "float16", "float32"]
normalization_modes = [True, False]



resized = crop_center(frame, size=(96, 96))
for grayscale in color_modes:
    for dtypes in data_types:
        for normalize in normalization_modes:
            colored = convert_color(resized, grayscale=grayscale)
            datatype_converted = convert_datatype(colored, dtype = dtypes)

            try:
                output = normalize_image(datatype_converted, normalize = normalize)
            except ValueError as e:
                if dtypes == "uint8" and normalize:
                    print("Expected error", e)
                    continue
                raise

            assert not (dtypes == "uint8" and normalize)
               
            expected_shape = (96,96) if grayscale else (96,96,3)
            assert output.shape == expected_shape
            assert output.dtype == np.dtype(dtypes)
            channel = 1 if grayscale else 3
            expected_memory = 96*96*channel*np.dtype(dtypes).itemsize

            assert output.nbytes == expected_memory

            if normalize:
                assert output.min() >= 0.0
                assert output.max() <= 1.0
            else:
                assert output.min() >= 0
                assert output.max() <= 255

            print("\nTest passed!")


            print("\nGrayscale:", grayscale)
            print("Data type:", dtypes)
            print("Normalization:", normalize)
            print("Output shape:", output.shape)
            print("Output dtype:", output.dtype)
            print("Memory usage:", output.nbytes)
            print("Minimum value:", output.min())
            print("Maximum value:", output.max())

