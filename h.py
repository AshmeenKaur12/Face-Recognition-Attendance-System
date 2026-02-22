import cv2 
import numpy as np 
import face_recognition 
import os 
from datetime import datetime 
import pandas as pd 

# Load known faces from 'dataset' folder 
path = 'dataset' 
images = [] 
classNames = [] 
myList = os.listdir(path) 
print('Encoding known faces...') 
for cl in myList: 
    curImg = cv2.imread(f'{path}/{cl}') 
    if curImg is not None: 
        images.append(curImg) 
        classNames.append(os.path.splitext(cl)[0])

def findEncodings(images): 
    encodeList = [] 
    for img in images: 
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB) 
        encodings = face_recognition.face_encodings(img) 
        if encodings: 
            encodeList.append(encodings[0]) 
    return encodeList 

# Use a fixed CSV filename for logging attendance 
csv_filename = 'attendance.csv' 

# Initialize the CSV file if it doesn't exist 
if not os.path.exists(csv_filename): 
    df = pd.DataFrame(columns=['Name', 'Time']) 
    df.to_csv(csv_filename, index=False) 
# Keep track of already marked names for this session 
marked_names = set() 

def markAttendance(name): 
    if name == "Unknown": 
        print("Unknown face detected. Not marking attendance.") 
        return 
    if name in marked_names: 
        print(f"{name} is already marked in this session.") 
        return 
    now = datetime.now() 
    dtString = now.strftime('%Y-%m-%d %H:%M:%S') 
    # Append a new row to the file 
    df = pd.DataFrame([[name, dtString]], columns=['Name', 'Time']) 
    df.to_csv(csv_filename, mode='a', header=False, index=False) 
    marked_names.add(name)  # Add to session tracker 
    print(f'{name} marked at {dtString}') 
# Encode known faces 
encodeListKnown = findEncodings(images) 
print('Encoding Complete.') 
cap = cv2.VideoCapture(0) 
while True: 
    success, img = cap.read() 
    if not success: 
        break 
    imgS = cv2.resize(img, (0, 0), fx=0.25, fy=0.25) 
    imgS = cv2.cvtColor(imgS, cv2.COLOR_BGR2RGB) 
    facesCurFrame = face_recognition.face_locations(imgS) 
    encodesCurFrame = face_recognition.face_encodings(imgS, facesCurFrame) 
    for encodeFace, faceLoc in zip(encodesCurFrame, facesCurFrame): 
        name = "Unknown" 
        if encodeListKnown: 
            matches = face_recognition.compare_faces(encodeListKnown, encodeFace) 
            faceDis = face_recognition.face_distance(encodeListKnown, encodeFace) 
            if len(matches) > 0: 
                matchIndex = np.argmin(faceDis) 
                if matches[matchIndex] and faceDis[matchIndex] < 0.5: 
                    name = classNames[matchIndex].upper() 
        y1, x2, y2, x1 = faceLoc 
        y1, x2, y2, x1 = y1 * 4, x2 * 4, y2 * 4, x1 * 4 
        color = (0, 255, 0) if name != "Unknown" else (0, 0, 255) 
        cv2.rectangle(img, (x1, y1), (x2, y2), color, 2) 
        cv2.rectangle(img, (x1, y2 - 35), (x2, y2), color, cv2.FILLED) 
        cv2.putText(img, name, (x1 + 6, y2 - 6), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2) 
        markAttendance(name) 
    cv2.imshow('Webcam', img) 
    if cv2.waitKey(1) & 0xFF == ord('q'): 
        break 
cap.release() 
cv2.destroyAllWindows() 