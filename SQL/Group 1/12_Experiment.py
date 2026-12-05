# 270 Degree clock Wise Rotation

import cv2
import numpy as np

img = cv2.imread("sample.jpeg")

out = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)

cv2.imshow("original", img)
cv2.imshow("output", out)
cv2.waitKey(0)
cv2.destroyAllWindows()