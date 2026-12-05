#BLACK HAT

import cv2
import numpy as np

gray = cv2.imread("sample.jpeg", cv2.IMREAD_GRAYSCALE)

kernel = np.ones((5,5), np.uint8)

out = cv2.morphologyEx(gray, cv2.MORPH_BLACKHAT, kernel)

cv2.imshow("gray_img", gray)
cv2.imshow("morphed_BLACKHAT", out)

cv2.waitKey(0)
cv2.destroyAllWindows()