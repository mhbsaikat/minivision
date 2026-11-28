import cv2

camera = cv2.VideoCapture(0)
success, frame = camera.read()

if not success:
    print("Capture falied")
    exit()

gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

print("Original shape", frame.shape)
print("Original memory", frame.nbytes, "bytes")
print("grayscale memory", gray.nbytes, "bytes")

cv2.imshow("original", frame)

for size in [224, 128, 96, 64, 32]:
    resized = cv2.resize(gray, (size, size), interpolation = cv2.INTER_AREA)
    print(f"{size} x {size} : resized.nbytes = {resized.nbytes} bytes")
    cv2.imshow(f"{size} x {size}", resized)

cv2.waitKey(0)
cv2.destroyAllWindows()
