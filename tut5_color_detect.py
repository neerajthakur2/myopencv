import cv2
import numpy as np
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
while True:
    ret, frame = cap.read()
    if not ret or frame is None:
        break
    hsv=cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    lower_blue=np.array([95,50,50])
    upper_blue=np.array([130,255,255])
    mask=cv2.inRange(hsv, lower_blue, upper_blue)
    result=cv2.bitwise_and(frame, frame, mask=mask)
    # cv2.imshow('frame', hsv)
    cv2.imshow('frame', result)
    cv2.imshow('Mask', mask)
    if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
cap.release()
cv2.destroyAllWindows() 
# Optional: remove tiny speckled noise
    # kernel = np.ones((5, 5), np.uint8)
    # mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)

    # result = cv2.bitwise_and(frame, frame, mask=mask)