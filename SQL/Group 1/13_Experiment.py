# affine transforamtion - tilting the iamge on a plane of x,y,z points

import cv2
import numpy as np

img = cv2.imread("sample.jpeg")

h, w = img.shape[:2]

p1 = np.float32([
    [50, 50],
    [200, 50],
    [50, 200]
])

p2 = np.float32([
    [65, 50],
    [200, 50],
    [50, 200]
])

M = cv2.getAffineTransform(p1, p2)

out = cv2.warpAffine(img, M, (w, h))

cv2.imshow("Original", img)
cv2.imshow("Output", out)

cv2.waitKey(0)
cv2.destroyAllWindows()