import cv2
import numpy as np

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

# Set a fixed square size for the entire canvas
SIZE = 600
HALF = SIZE // 2

while True:
    ret, frame = cap.read()
    if not ret or frame is None:
        break

    # Lock the frame to a fixed 600x600 square immediately
    frame = cv2.resize(frame, (SIZE, SIZE))
    smaller_frame = cv2.resize(frame, (HALF, HALF))

    image = np.zeros((SIZE, SIZE, 3), np.uint8)

    # Now 90-degree rotations fit natively without any extra resizing!
    image[:HALF, :HALF] = cv2.rotate(smaller_frame, cv2.ROTATE_90_COUNTERCLOCKWISE)
    image[HALF:, :HALF] = cv2.rotate(smaller_frame, cv2.ROTATE_90_CLOCKWISE)
    image[:HALF, HALF:] = cv2.rotate(smaller_frame, cv2.ROTATE_90_COUNTERCLOCKWISE)
    image[HALF:, HALF:] = smaller_frame

    cv2.imshow('frame', image)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
