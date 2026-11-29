import cv2
import os
import numpy


path = "Data Sets"
faces = []
labels = []
names = {}
id = 0
for (subdirectories,directories,files) in os.walk(path):
    for directory in directories :
        names[id] = directory
        directorypath = os.path.join(path,directory)
        for file in os.listdir(directorypath) :
            filepath = os.path.join(directorypath,file)
            faces.append(cv2.imread(filepath,0))
            labels.append(id)
    id += 1
width,height = 130,100
(faces,labels) = [numpy.array(lis) for lis in [faces,labels]]
#training the model
model = cv2.face.LBPHFaceRecognizer_create()
model.train(faces,labels)
video = cv2.VideoCapture(0)
facerecognise = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

while True:
    boolean, frame = video.read()
    greyimage = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    detectedfaces = facerecognise.detectMultiScale(greyimage,1.3,4)
    for face in detectedfaces:
        x,y,w,h = face
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,0,0),1)
        face = greyimage[y:y+h,x:x+w]
        face = cv2.resize(face,(130,100))
        label, preaccuracy = model.predict(face)
        if preaccuracy < 500 :
            cv2.putText(frame,"%s-%.0f"%(names[label],preaccuracy),(x-10,y-10),cv2.FONT_HERSHEY_COMPLEX,1,(0,0,0))
    cv2.imshow("Face Recognition",frame)
    key = cv2.waitKey(10)
    if key == 27 :
        break





    

                  








