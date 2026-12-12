import cv2
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

while True:
    ret, frame = cap.read()
    if not ret or frame is None:
        break
    #rotate the frame 90 degrees clockwise
    # frame = cv2.rotate(frame, cv2.ROTATE_90_CLOCKWISE)
    #resize
    # larger_frame = cv2.resize(frame, (800, 800))
    cv2.imshow('frame', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    

cap.release()
cv2.destroyAllWindows()    