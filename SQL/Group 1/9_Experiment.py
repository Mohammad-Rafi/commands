#Image Scaling

import cv2
import numpy as np

img = cv2.imread("sample.jpeg")

bigger = cv2.resize(img, (500, 500))
smaller = cv2.resize(img, (100, 100))

cv2.imshow("bigger", bigger)
cv2.imshow("smaller", smaller)
cv2.waitKey(0)
cv2.destroyAllWindows()