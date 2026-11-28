import cv2
import numpy as np 

camera = cv2.VideoCapture(0)
success, frame = camera.read()
camera.release()

if not success:
    print("Capture failed")
    exit()

size = 96

# pipeline A: Gray scale convertion than Resized

gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
resized_a = cv2.resize(gray, (size, size), interpolation = cv2.INTER_AREA)

# pipeline B: Resized than Gray scale convertion

resized_b = cv2.resize(frame, (size, size), interpolation = cv2.INTER_AREA)
gray_b = cv2.cvtColor(resized_b, cv2.COLOR_BGR2GRAY)

diff = cv2.absdiff(resized_a, gray_b) ## Calculate absolute pixel-by-pixel differences

print("Total pixel: ", resized_a.size)
print("Identical image: ",np.array_equal(resized_a, gray_b))
print("difference pixels: ", np.count_nonzero(diff))
print("Mean absolute difference:", np.mean(diff))
print("Maximum difference:", np.max(diff))

cv2.imshow("Pipeline A", resized_a)
cv2.imshow("Pipeline B", gray_b)
cv2.imshow("Difference", diff)

cv2.waitKey(0)
cv2.destroyAllWindows()