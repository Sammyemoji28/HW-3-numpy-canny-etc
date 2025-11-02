
import cv2
import numpy as np

start_Point = (0,0)
end_Point = (75, 75)
color = (0, 0, 255)
thickness = 5

img = cv2.imread("HW 3 - canny, crop, borders, numpy\dog.jpg")
cv2.imshow("image", img)

borderImg = cv2.copyMakeBorder(img, 10, 10, 10, 10, cv2.BORDER_CONSTANT, value = 1)
borderImg2 = cv2.copyMakeBorder(img, 200, 5, 5, 5, cv2.BORDER_REFLECT, value = 1)

cv2.imshow("constant border", borderImg)
cv2.imshow("reflect border", borderImg2)

cv2.waitKey(0)

cannyImg = cv2.Canny(img, 125, 100)
croppedImg = img[50:150, 20:170]

cv2.imshow("Canny Img", cannyImg)
cv2.imshow("Cropped", croppedImg)

ones = np.ones((5, 5))
print(ones, '\n')

zeros = np.zeros((2,4))
print(zeros, '\n')

randint = np.random.randint(1, 10, (3, 3))
print(randint, '\n')

imgWithLine = cv2.line(img, start_Point, end_Point, color, thickness)

cv2.imshow("img with line", imgWithLine)

cv2.waitKey(0)
cv2.destroyAllWindows()
