#Gray Scale

import cv2
import numpy as np

img = cv2.imread("sample.jpeg")

out = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

cv2.imshow("Original", img)
cv2.imshow("Output", out)

cv2.waitKey(0)
cv2.destroyAllWindows()