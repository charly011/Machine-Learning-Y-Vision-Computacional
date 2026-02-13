import cv2
from moviepy.editor import VideoFileClip
import pygame

VideoReal = "babyshark.mp4"
videoR = VideoFileClip(VideoReal)
audio = videoR.audio
pygame.mixer.init()
audio.write_audiofile("temp_audio.wav")
pygame.mixer.music.load("temp_audio.wav")
pygame.mixer.music.play()

video = cv2.VideoCapture(VideoReal)
fps = video.get(cv2.CAP_PROP_FPS)
tiempo = int(500/fps)
print(fps)

while True:
    f,frame = video.read()
    if f == True:
        cv2.namedWindow("Frame", cv2.WINDOW_NORMAL)
        cv2.imshow("Frame", frame)
        if cv2.waitKey(tiempo) & 0xFF == ord('q'):
            print("SALISTE")
            
            break
    else:
        break
    
video.release() 
cv2.destroyAllWindows 