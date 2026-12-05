#Histogram Equalization

import cv2
import numpy as np

img = cv2.imread("sample.jpeg")

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
out = cv2.equalizeHist(gray)

cv2.imshow("original", img)
cv2.imshow("output", out)
cv2.waitKey(0)
cv2.destroyAllWindows()