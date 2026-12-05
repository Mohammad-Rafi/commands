#image dialtion

import cv2
import numpy as np

img = cv2.imread("sample.jpeg")

kernel = np.ones((5,5), np.uint8)
out = cv2.dilate(img, kernel, iterations=1)

cv2.imshow("original", img)
cv2.imshow("output", out)
cv2.waitKey(0)
cv2.destroyAllWindows()