import cv2

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Camera not open")
    exit()

while True:
    success, frame = camera.read()
    if not success:
        print("Cannot capture frame")
        break

    cv2.imshow("minivision", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()