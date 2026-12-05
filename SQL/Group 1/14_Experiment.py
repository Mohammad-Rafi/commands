# Perspective transforamtion

import cv2
import numpy as np

img = cv2.imread("sample.jpeg")

h, w  = img.shape[:2]

p1 = np.float32([
    [50, 50],     # Top Left
    [300, 50],    # Top Right
    [50, 300],    # Bottom Left
    [300, 300]    # Bottom Right
])

p2 = np.float32([
    [0, 0],
    [w, 0],
    [0, h],
    [w, h]
])

M = cv2.getPerspectiveTransform(p1, p2)
out = cv2.warpPerspective(img, M, (w, h))

cv2.imshow("Original", img)
cv2.imshow("Perspective", out)

cv2.waitKey(0)
cv2.destroyAllWindows()
