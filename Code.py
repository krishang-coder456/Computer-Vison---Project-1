import cv2

img = cv2.imread('sun_pic.png')
cv2.imshow('image', img)
gry_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imshow('gray image', gry_img)

resized_img = cv2.resize(img, (200, 200))
cv2.imshow('resized_image', resized_img)
cv2.rectangle(img, (5, 1), (150, 150), (106, 52, 96), 2)
cv2.imshow('rect_image', img)

cv2.waitKey(0)