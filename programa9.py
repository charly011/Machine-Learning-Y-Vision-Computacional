import cv2
import numpy as np
img = cv2.imread("circuloscolor.jpg",)

hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
verde1 = np.array([25, 20, 20])
verde2 = np.array([65,255,255])
azul1 = np.array([100,20,20])
azul2 = np.array([140,255,255])
rojo1 = np.array([0,100,20])
rojo2 = np.array([10,255,255])
rojo3 = np.array ([160,100,20])
rojo4 = np.array ([180,255,255])
kernel = np.ones((7,7), np.uint8)

###################################################################
mascararojo1 = cv2.inRange(hsv, rojo1, rojo2)
mascararojo2 = cv2.inRange(hsv, rojo3, rojo4)
mascararojo = cv2.add(mascararojo1, mascararojo2)
mascaraazul = cv2.inRange(hsv, azul1, azul2)
mascaraverde = cv2.inRange(hsv, verde1, verde2)

###################################################################

mascaraverdeyazul = cv2.add(mascaraverde, mascaraazul)
mascara = cv2.add(mascaraverdeyazul, mascararojo)
mascara = cv2.morphologyEx(mascara, cv2.MORPH_CLOSE, kernel)
mascara = cv2.morphologyEx(mascara, cv2.MORPH_OPEN, kernel)

###################################################################

resultado = cv2.bitwise_and(img, img, mask=mascara)
resultado[mascara > 0] = [0, 0, 255]

cv2.imwrite("mascara.jpg", resultado) #guardamos las imagen de la mascara

alpha = 0.9 #influencia de la primera imagen
beta = 0.9 #el pesos de la influencia de la segunda imagen
gamma = 0 #es el valor de compensacion

union = cv2.addWeighted(resultado, alpha, img, beta, gamma)

cv2.imshow("Concatenacion", union)
cv2.imshow("Mascara", resultado)
cv2.imshow("Imagen", img)
cv2.waitKey(0)
cv2.destroyAllWindows()