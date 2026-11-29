import cv2
import numpy as np

# camera = cv2.VideoCapture(0)
# success, frame = camera.read()
# camera.release()
# if not success:
#     print("Failed to capture image")
#     exit()

# resized = cv2.resize(frame, (96,96), interpolation=cv2.INTER_AREA)
# gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)

# # method A: Float32 with truncation
# normalized32 = gray.astype(np.float32) / 255.0
# recoverd_a = (normalized32 * 255).astype(np.uint8)
# diff_a = cv2.absdiff(gray, recoverd_a)

# print("Method A:Different pixels:", np.sum(diff_a > 0))
# print("Method A:Mean absolute difference:", np.mean(diff_a))
# print("Method A:Maximum pixel difference:", np.max(diff_a))
# print("Method A:Images identical:", np.array_equal(gray, recoverd_a))


# # method B: Float32 with rounding
# recoverd_b = np.round(normalized32 * 255).astype(np.uint8)
# diff_b = cv2.absdiff(gray, recoverd_b)

# print("Method B:Different pixels:", np.sum(diff_b > 0))
# print("Method B:Mean absolute difference:", np.mean(diff_b))
# print("Method B:Maximum pixel difference:", np.max(diff_b))
# print("Method B:Images identical:", np.array_equal(gray, recoverd_b))


# # method C: Float16 with rounding
# normalized16 = gray.astype(np.float16) / np.float16(255.0)
# recoverd_c = np.round(normalized16 * np.float16(255.0)).astype(np.uint8)

# diff_c = cv2.absdiff(gray, recoverd_c)

# print("Method C:Different pixels:", np.sum(diff_c > 0))
# print("Method C:Mean absolute difference:", np.mean(diff_c))
# print("Method C:Maximum pixel difference:", np.max(diff_c))
# print("Method C:Images identical:", np.array_equal(gray, recoverd_c))


# #Print the memory consumption of normalized32 and normalized16.
# print("Memory consumption of normalized32:", normalized32.nbytes, "bytes")
# print("Memory consumption of normalized16:", normalized16.nbytes, "bytes")




print("\nComplete Pixel Range Test")

pixels = np.arange(256, dtype=np.uint8)
print("Original pixels:", pixels)
normalized32 = pixels.astype(np.float32) / 255.0
print("Normalized32:", normalized32)
normalized16 = pixels.astype(np.float16) / np.float16(255.0)
print("Normalized16:", normalized16)

a = (normalized32 * 255.0).astype(np.uint8)
print("recovered from normalized32:", a)

b = np.round(normalized32 * 255.0).astype(np.uint8)
print("recovered from normalized32 with rounding:", b)

c = np.round(normalized16 * np.float16(255.0)).astype(np.uint8)
print("recovered from normalized16 with rounding:", c)

print("Total tested values:", pixels.size)
print("Method A errors:", np.count_nonzero(pixels != a))
print("Method B errors:", np.count_nonzero(pixels != b))
print("Method C errors:", np.count_nonzero(pixels != c))