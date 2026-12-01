import cv2

Cars = cv2.VideoCapture("Cars.mp4")
while Cars.isOpened() :
    boolean, frame = Cars.read()
    grayscaleimage = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    carrecognise = cv2.CascadeClassifier("cars (1).xml")
    cars = carrecognise.detectMultiScale(grayscaleimage,1.4,1)
    for car in cars:
        x,y,w,h = car
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,0,0),3)
    cv2.imshow("Car Recognition",frame)
    key = cv2.waitKey(10)
    if key == 27:
        break


