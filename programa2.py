import cv2
from tkinter import messagebox
import easygui as ventana

imagen = None
extensio = ["*.jpg", "*.jpeg", "*.png", "*.gif"]
imagen = ventana.fileopenbox(msg="Seleccione una imagen", title="Buscador de imagenes",default="", filetypes=extensio)
ext = imagen[len(imagen)-4:]

if ext in [".jpg", "jpeg", ".png"]:
    print ("correcto")
    messagebox.showinfo("Correcto","Imagen encontrada")
    img = cv2.imread(imagen)
    print(img)
    alto, ancho, f= img.shape 
    print(alto, ancho) 

    copia = img.copy() 
    copia = cv2.resize(copia, (0,0), fx=0.5, fy=0.5) 
    alto2, ancho2,_= copia.shape 
    print(alto2, ancho2) 

    cv2.imwrite("copia.jpeg", copia) 
    cv2.imshow("imagencopia", copia) 

    cv2.imshow("imagen", img) 
    cv2.waitKey(0)
    cv2.destroyAllWindows()

else: 
    print("Error")
    messagebox.showinfo("Error","Imagen incorrecta")

R,G,B = cv2.split(img)
img2 = cv2.cvtColor(copia, cv2.COLOR_BGR2HSV)
H,S,V = cv2.split(img2)

#ESTOS ES EN FORMATO HSV DE LA IMAGEN
cv2.namedWindow("H", cv2.WINDOW_NORMAL)
cv2.imshow("H", H)

cv2.namedWindow("H", cv2.WINDOW_NORMAL)
cv2.imshow("S", S)

cv2.namedWindow("H", cv2.WINDOW_NORMAL)
cv2.imshow("V", V)

'''
#ESTOS ES EN FORMATO RGB DE LA IMAGEN
cv2.namedWindow("R", cv2.WINDOW_NORMAL)
cv2.imshow("R", R)

cv2.namedWindow("G", cv2.WINDOW_NORMAL)
cv2.imshow("G", G)

cv2.namedWindow("B", cv2.WINDOW_NORMAL)
cv2.imshow("B", B)

'''
cv2.namedWindow("imagen", cv2.WINDOW_NORMAL)
cv2.imshow("imagen", img)
cv2.waitKey(0)
cv2.destroyAllWindows()