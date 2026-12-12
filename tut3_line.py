import cv2
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
while True:
    ret, frame = cap.read()
    if not ret or frame is None:
        break
    width=cap.get(3)
    height=cap.get(4)
    img1=cv2.line(frame, (0, 0), (int(width), 0), (0, 255, 0), 10)
    img2=cv2.line(img1, ((int(width)), 0), (int(width), int(height)), (0, 0, 255), 10)
    img3=cv2.line(img2, (0, int(height)), (int(width), int(height)), (255, 0, 0), 10)
    img4=cv2.line(img3, (0, 0), (0, int(height)), (255, 0, 0), 10)
    cv2.imshow('frame', img4)
    if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
width=cap.get(3)
height=cap.get(4)
print("Width: ", width)
print("Height: ", height)
cap.release()
cv2.destroyAllWindows()  