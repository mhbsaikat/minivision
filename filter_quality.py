## Here we will do Artificial noise generation
# Gaussian noise generation and Salt and pepper noise generation

import cv2
import numpy as np

from preprocessing import preprocess


def apply_filter(image, method, kernel_size):
    if method == "mean":
        return cv2.blur(image, (kernel_size, kernel_size))

    elif method == "median":
        return cv2.medianBlur(image, kernel_size)

    elif method == "gaussian":
        return cv2.GaussianBlur(image, (kernel_size, kernel_size), 0)

    elif method == "bilateral":
        return cv2.bilateralFilter(image, kernel_size, 50, 50)
    
    else:
        raise valueError("Unsupported filter method")

def calculate_mae(original, filtered):
    original = original.astype(np.float32)
    filtered = filtered.astype(np.float32)

    difference = original - filtered

    absolute_error = np.abs(difference)

    mae = np.mean(absolute_error)
    return mae

def calculate_mse(original, filtered):
    original = original.astype(np.float32)
    filtered = filtered.astype(np.float32)

    difference = original - filtered

    squared_error = difference ** 2

    mse = np.mean(squared_error)
    return mse

def calculate_psnr(original, filtered):
    mse = calculate_mse(original, filtered)

    if mse == 0:
        return float("inf")
    
    max_pixel = 255.0
    psnr = 10 * np.log10((max_pixel ** 2)/mse)

    return psnr





# test_original = np.array(

#     [[50, 100],
#     [150, 200]],
#     dtype = np.uint8
# )

# test_filter = np.array(
#     [[60, 90],
#     [150, 180]],
#     dtype = np.uint8
# )


# mae = calculate_mae(test_original, test_filter)
# mse = calculate_mse(test_original, test_filter)
# psnr = calculate_psnr(test_original, test_filter)

# print("MAE: ", mae)
# print("MSE: ", mse)
# print("PSNR: ", psnr)


# assert np.isclose(mae, 10.0)
# assert np.isclose(mse, 150.0)
# assert np.isclose(psnr, 26.3699, atol=0.0001)

# print("All metric calculation tests passed")

# assert calculate_mae(test_original, test_original) == 0
# assert calculate_mse(test_original, test_original) == 0
# assert np.isinf(
#     calculate_psnr(test_original, test_original)
# )

# print("Perfect reconstruction tests passed!")

camera = cv2.VideoCapture(0)
success, frame = camera.read()
camera.release()
gray = preprocess(frame)

if not success:
    print("Failed to capture image from camera.")
    exit()


# gaussian noise generation
rng = np.random.default_rng()
noise = rng.normal(loc = 0, scale = 20, size=gray.shape)

gaussian_noisy = gray.astype(np.float32) + noise

gaussian_noisy = np.clip(gaussian_noisy, 0, 255).astype(np.uint8)

# salt and pepper noise generation
salt_pepper_noisy = gray.copy()
random_values = rng.random(size=gray.shape)
salt_pepper_noisy[random_values < 0.05] = 0
salt_pepper_noisy[random_values > 0.95] = 255

# images = {
#     "original":gray,
#     "gaussian noise": gaussian_noisy,
#     "salt and pepper noise": salt_pepper_noisy
# }

noisy_images = {
    "Gaussian Noise": gaussian_noisy,
    "Salt and Pepper Noise": salt_pepper_noisy
}

print("\nNOISY BASELINE")

for name, image in noisy_images.items():

    mae = calculate_mae(gray, image)
    mse = calculate_mse(gray, image)
    psnr = calculate_psnr(gray, image)

    print(f"\nNoise type: {name}")
    print(f"MAE: {mae:.4f}")
    print(f"MSE: {mse:.4f}")
    print(f"PSNR: {psnr:.4f} dB")


# for name, image in images.items():
#     assert image.shape == gray.shape
#     assert image.dtype == gray.dtype
#     assert image.nbytes == gray.nbytes

#     print("\n Image: ", name)
#     print("Shape: ", image.shape)
#     print("Data type: ", image.dtype)
#     print("Number of bytes: ", image.nbytes)
#     print("Min value: ", image.min())
#     print("Max value: ", image.max())
# print("All noise generation tests pass")

filter_methods = [
    "mean",
    "gaussian",
    "median",
    "bilateral"
]

kernel_sizes = [3, 5, 7]

print("\n==FILTERING QUALITY COMPARISON ==")
for noise_name, noisy_image in noisy_images.items():
    print("\nNoise Type: ", noise_name)
     
    for method in filter_methods:
        for kernel_size in kernel_sizes:
            filtered_img = apply_filter(noisy_image, method, kernel_size)

            assert filtered_img.shape == gray.shape
            assert filtered_img.dtype == gray.dtype
            assert filtered_img.nbytes == gray.nbytes

            mae = calculate_mae(gray, filtered_img)
            mse = calculate_mse(gray, filtered_img)
            psnr = calculate_psnr(gray, filtered_img)

            print("\n Filter: ", method)
            print("Kernel Size: ", kernel_size)
            print("MAE: ", mae)
            print("MSE: ", mse)
            print("PSNR: ", psnr)
            print("-"*30)
print("All filtering qulaity pass")





# for name, image in images.items():
#     display_image = cv2.resize(image, (256, 256), interpolation=cv2.INTER_AREA)
#     cv2.imshow(name, display_image)

# cv2.waitKey(0)
# cv2.destroyAllWindows()
