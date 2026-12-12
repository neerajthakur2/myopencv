import cv2
import numpy as np
img=cv2.imread("images/chessboard.png")
img=cv2.resize(img,(0,0),fx=0.5,fy=0.5) 
img_grey=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)  
corners=cv2.goodFeaturesToTrack(img_grey,200,0.01,10)
corners=np.intp(corners)
for corner in corners:
    x,y=corner.ravel()
    cv2.circle(img,(x,y),5,(0,255,0),-1)
    
 
cv2.imshow("Image", img)

cv2.waitKey(0)
cv2.destroyAllWindows()