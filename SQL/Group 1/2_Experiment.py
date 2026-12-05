#Gaussian Blur

import cv2
import numpy as np

img = cv2.imread("sample.jpeg")

# out = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) --> exp 1 (gray scale)

out = cv2.GaussianBlur(img, (15,15), 0)

cv2.imshow("original", img)
cv2.imshow("output", out)
cv2.waitKey(0)
cv2.destroyAllWindows()