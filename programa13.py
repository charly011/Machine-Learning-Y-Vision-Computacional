import cv2
import numpy as np
import imutils
from datetime import datetime

camara= cv2.VideoCapture("babyshark.mp4")
camara.set(cv2.CAP_PROP_FRAME_WIDTH, 1080)
camara.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)


while(camara.isOpened()):
    f,frame = camara.read()
    if f == False:
        break
    else:
        tiempo = datetime.now()
        
        
        frame = imutils.resize(frame, width=1080)
        framegris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        # Rojo bajo
        rojo1 = np.array([0, 120, 70])
        rojo2 = np.array([5, 255, 255])

        # Rojo alto
        rojo3 = np.array([170, 120, 70])
        rojo4 = np.array([180, 255, 255])
        kernel = np.ones((7,7), np.uint8)
        mask1 = cv2.inRange(hsv, rojo1, rojo2)
        mask2 = cv2.inRange(hsv, rojo3, rojo4)
        mask_rojo = mask1 | mask2
        mascara = cv2.morphologyEx(mask_rojo, cv2.MORPH_CLOSE, kernel)
        mascara = cv2.morphologyEx(mask_rojo, cv2.MORPH_OPEN, kernel)
        resultado = cv2.bitwise_and(frame, frame, mask=mascara)
        resultado[mascara > 0] = [255, 0, 0]
        nuevo = cv2.add(frame, resultado)
        
        
        framegris = cv2.cvtColor(framegris, cv2.COLOR_GRAY2BGR)
        framegris = cv2.add(framegris, resultado)
        
        cv2.imshow("Nuevo", nuevo)
        cv2.imshow("Resultado", resultado)
        
        cv2.namedWindow("vIDEOGRIS", cv2.WINDOW_NORMAL)
        cv2.imshow("vIDEOGRIS", framegris)
        cv2.namedWindow("Frame", cv2.WINDOW_NORMAL)
        cv2.imshow("Frame", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            nombre = "archivo" + str(tiempo.second)+ ".jpg"
            cv2.imwrite(nombre, framegris)
            print("imagen guardada")
            
    if cv2.waitKey(1) & 0xFF == ord('a'):
        break

camara.release() 
cv2.destroyAllWindows 