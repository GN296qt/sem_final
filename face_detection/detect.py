import cv2

# load face haarcascade
face_cascade = cv2.CascadeClassifier("face_detection/haarcascade_frontalface_default.xml")

# start webcam
camera = cv2.VideoCapture(0)


while True :

    # capture frame
    status , frame = camera.read()
    if not status :
        print("image colud not capture")
        break

    
    # gray scale convert
    gray = cv2.cvtColor(frame , cv2.COLOR_BGR2GRAY)

    # detected face
    faces = face_cascade.detectMultiScale(gray,1.3,5,minSize = (100,100))

    # for every detected face
    for(x,y,w,h) in faces :
        # draw rectangle 
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)

        if len(faces)>0 :
           cv2.putText(frame ,"Look straight into camera",(x,y-30),cv2.FONT_HERSHEY_SIMPLEX,0.6,(0,255,0),2)
    
    
    # display
    cv2.imshow("live attandance",frame)

    # quit condition
    if cv2.waitKey(1) & 0xFF == ord('q') :
        print("quitting")
        break

# release resources
camera.release()
cv2.destroyAllWindows()
    