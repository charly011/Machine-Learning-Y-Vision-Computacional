#rangos de colores
#Verde
#verde claro: 25,20,20
#verde oscuro: 70,255,255

#Azul
#azul claro: 100,20,20
#azul oscuro: 140,255,255

#Rojo
#rojo claro1: 0,100,20
#rojo oscuro: 10,255,255
#rojo claro2: 160,100,20
#rojo oscuro2: 180,255,255

#Amarillo
#amarillo claro: 20,100,20
#amarillo oscuro: 30,255,255

#blanco
#blanco claro: 220,220,220
#blanco oscuro: 255,255,255

import numpy as np
import cv2
img = cv2.imread("colores1.png",)
cv2.putText(img, "colores a cambiar", (200, 50), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 0, 255), 2)

hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
verde1 = np.array([25, 20, 20])
verde2 = np.array([70,255,255])
kernel = np.ones((7,7), np.uint8)

mascara = cv2.inRange(hsv, verde1, verde2)
mascara = cv2.morphologyEx(mascara, cv2.MORPH_CLOSE, kernel)
mascara = cv2.morphologyEx(mascara, cv2.MORPH_OPEN, kernel)

resultado = cv2.bitwise_and(img, img, mask=mascara)
contorno,_ = cv2.findContours(mascara, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

for i in contorno:
    area = cv2.contourArea(i)
    if area > 500:
        cv2.drawContours(resultado, [i], -1, (0, 255, 0), 2)
        print(area)
        x, y, w, h = cv2.boundingRect(i)
        areas= f"Area: {int(area)}"
        cv2.putText(resultado, areas, (x, y-10), cv2.FONT_HERSHEY_COMPLEX, 0.5, (255, 0, 0), 2)

cv2.imshow("resultado", resultado)
cv2.imshow("mascara", mascara)
cv2.imshow("hsv", hsv)
cv2.imshow("Imagen", img)
cv2.waitKey(0)
cv2.destroyAllWindows()