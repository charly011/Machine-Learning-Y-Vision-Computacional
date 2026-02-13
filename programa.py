from tkinter import messagebox
import cv2
import easygui as ventana
imagen = None
extensio = ["*.jpg", "*.jpeg", "*.png", "*.gif"]
imagen = ventana.fileopenbox(msg="Seleccione una imagen", title="Buscador de imagenes",default="", filetypes=extensio)

#print(imagen[len(imagen)-3:])
ext = imagen[len(imagen)-4:]

if ext in [".jpg", "jpeg", ".png"]:
    print ("correcto")
    messagebox.showinfo("Correcto","Imagen encontrada")
    #img = cv2.imread("img4.jpeg") #optener la imagen dentro de la carpeta misma
    img = cv2.imread(imagen)
    print(img)
    alto, ancho, f= img.shape #optener el alto y ancho de la imagen y el _ es para ignorar el tercer valor
    print(alto, ancho) #para imprimir la escala de la imagen

    copia = img.copy() #para copiar la imagen y modificarla
    copia = cv2.resize(copia, (0,0), fx=0.5, fy=0.5) #para modificar la escala de la imagen
    alto2, ancho2,_= copia.shape #optener el alto y ancho de la imagen copiada
    print(alto2, ancho2) #imprimo el ancho y alto de la imagen copiada

    cv2.imwrite("copia.jpeg", copia) #para guardar la imagen copiada dentro de la carpeta

    #cv2.namedWindow("imagencopia", cv2.WINDOW_NORMAL) #para poder redimencionar la ventana
    cv2.imshow("imagencopia", copia) #para mostrar la imagen

    #cv2.namedWindow("imagen", cv2.WINDOW_NORMAL) #para poder redimencionar la ventana
    cv2.imshow("imagen", img) #para mostrar la imagen
    cv2.waitKey(0)
    cv2.destroyAllWindows()

else: 
    print("Error")
    messagebox.showinfo("Error","Imagen incorrecta")
    


