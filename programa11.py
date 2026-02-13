import cv2
import numpy as np
videoReal = "babyshark.mp4"

video = cv2.VideoCapture(videoReal)
fps = video.get(cv2.CAP_PROP_FPS)
tiempo = int(10000/fps)
print(fps)

while True:
    f,frame = video.read()
    if f == True:
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        rojo1 = np.array([0,100,20])
        rojo2 = np.array([10,255,255])
        rojo3 = np.array ([160,100,20])
        rojo4 = np.array ([180,255,255])
        kernel = np.ones((7,7), np.uint8)
        mascararojo1 = cv2.inRange(hsv, rojo1, rojo2)
        mascararojo2 = cv2.inRange(hsv, rojo3, rojo4)
        mascararojo = cv2.add(mascararojo1, mascararojo2)
        mascara = cv2.morphologyEx(mascararojo, cv2.MORPH_CLOSE, kernel)
        mascara = cv2.morphologyEx(mascararojo, cv2.MORPH_OPEN, kernel)
        
        resultado = cv2.bitwise_and(frame, frame, mask=mascara)
        resultado[mascara > 0] = [0, 0, 255]

        cv2.namedWindow("NuevoFrame", cv2.WINDOW_NORMAL)
        cv2.imshow("NuevoFrame", resultado)
        
        cv2.namedWindow("Frame", cv2.WINDOW_NORMAL)
        cv2.imshow("Frame", frame)
        if cv2.waitKey(tiempo) & 0xFF == ord('q'):
            print("SALISTE")
            
            break
    else:
        break
    
video.release() 
cv2.destroyAllWindows 