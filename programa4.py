import cv2
img = cv2.imread("img1.jpeg")
alto,ancho,_ = img.shape
print (alto,ancho)

# Dividir la imagen verticalmente en dos partes (lado izquierdo y derecho)
mitad_ancho = ancho // 2

# Parte izquierda (primera mitad)
parte = img[:, 0:mitad_ancho]
cv2.imwrite("parte.jpeg", parte)
cv2.namedWindow("Parte Izquierda", cv2.WINDOW_NORMAL)
cv2.imshow("Parte Izquierda", parte)
print("Dimensiones parte izquierda:", parte.shape)

# Parte derecha (segunda mitad)
parte2 = img[:, mitad_ancho:ancho]
cv2.imwrite("parte2.jpeg", parte2)
cv2.namedWindow("Parte Derecha", cv2.WINDOW_NORMAL)
cv2.imshow("Parte Derecha", parte2)
print("Dimensiones parte derecha:", parte2.shape)
 

cv2.namedWindow("Imagen Original", cv2.WINDOW_NORMAL)
cv2.imshow("Imagen Original", img)
cv2.waitKey(0)
cv2.destroyAllWindows()