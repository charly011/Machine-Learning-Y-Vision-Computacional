import cv2

img = cv2.imread("img1.jpeg",)
img2 = img.copy()
img2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)

cv2.imwrite("Gris.jpeg", img2)
img2 = cv2.imread("Gris.jpeg",)

#cv2.namedWindow("Gris", cv2.WINDOW_NORMAL)
#cv2.imshow("Gris", img2)

##concatenamos las matrices para mostrar ambas imagenes
img3 = cv2.hconcat([img, img2])
cv2.namedWindow("Concatenada", cv2.WINDOW_NORMAL)
cv2.imshow("Concatenada", img3)

#cv2.namedWindow("Imagen", cv2.WINDOW_NORMAL)
#cv2.imshow("Imagen", img)

cv2.waitKey(0)
cv2.destroyAllWindows()