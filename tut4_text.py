import cv2
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
while True:
    ret, frame = cap.read()
    if not ret or frame is None:
        break
    width=cap.get(3)
    height=cap.get(4)
    img1=cv2.line(frame, (0, 0), (int(width), 0), (0, 255, 0), 10)
    img2=cv2.rectangle(img1, (0, 0), (int(width), int(height)), (0, 255, 0), 10)
    img3=cv2.circle(img2, (int(width/2), int(height/2)), 100, (255, 0, 0), 10)
    font = cv2.FONT_HERSHEY_SIMPLEX
    img5=cv2.putText(img3, "Neeraj Thakur", (10, 30), font, 1, (0, 255, 0), 2)
    cv2.imshow('frame', img5)
    if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
cap.release()
cv2.destroyAllWindows() 