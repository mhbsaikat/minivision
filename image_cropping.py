import cv2
import numpy as np

camera = cv2.VideoCapture(0)
success, frame = camera.read()
camera.release()
if not success:
    print("Failed to capture image")
    exit()


x1 = 160
x2 = 480
y1 = 120
y2 = 360

roi_view = frame[y1:y2, x1:x2]

roi_copy = roi_view.copy()



# modify roi view
roi_view[:] = 0

# modify roi copy
roi_copy[:] = 0

cv2.imshow("Original Image", frame)
cv2.imshow("ROI View", roi_view)
cv2.imshow("ROI Copy", roi_copy)
cv2.waitKey(0)
cv2.destroyAllWindows()


print("Original Image shape: ", frame.shape)
print("ROI View shape: ", roi_view.shape)
print("ROI Copy shape: ", roi_copy.shape)

print("Original image memory usage: ", frame.nbytes)
print("ROI view memory usage: ", roi_view.nbytes)
print("ROI copy memory usage: ", roi_copy.nbytes)

print("Check shared memory original frame and ROI view: ", np.shares_memory(frame, roi_view))
print("Check shared memory original frame and ROI copy: ", np.shares_memory(frame, roi_copy))