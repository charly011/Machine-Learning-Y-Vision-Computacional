import cv2
img = cv2.imread("fondo.jpeg",)
img1 = cv2.imread("stitch.png",)

alto, ancho,_ = img.shape
alto1,ancho1,_ = img1.shape

if(alto + ancho) > (alto1 + ancho1):
    img = cv2.resize(img, (ancho1, alto1))
else:
    img1 = cv2.resize(img1, (ancho, alto))

alpha = 0.5 #influencia de la primera imagen
beta = 0.9 #el pesos de la influencia de la segunda imagen
gamma = 0 #es el valor de compensacion

resultado = cv2.addWeighted(img, alpha, img1, beta, gamma)
cv2.imwrite("resultado.jpeg", resultado)
resultado = cv2.imread("resultado.jpeg")



cv2.imshow("Resultado", resultado)
cv2.imshow("Imagen", img)
cv2.imshow("Imagen1", img1)
cv2.waitKey(0)
cv2.destroyAllWindows()