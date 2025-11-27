##git clone https://github.com/ultralytics/yolov5
##cd yolov5
##pip install -r requirements.txt

import torch
import matplotlib.pyplot as plt
import numpy as np
import cv2
import pyttsx3

model = torch.hub.load('ultralytics/yolov5', 'yolov5s')

cap = cv2.VideoCapture(0)
count = 0
while cap.isOpened():
    count+=1
    ret, frame = cap.read()
    
    
    results = model(frame)
    cv2.imshow('YOLO', np.squeeze(results.render()))
    detected_objects2 = []
    
    if cv2.waitKey(10) & 0xFF == ord('q'):
        break
    
    
    if count%10==0:
        for i in results.xyxyn:
            for j in i:
                detected_objects2.append(results.names[(int(j[5]))])
        engine = pyttsx3.init()
        for i in detected_objects2:
            engine.say(i+' detected')
            engine.runAndWait()
        
            
        
cap.release()
cv2.destroyAllWindows()
