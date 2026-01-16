import cv2
face_cap= cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
video_cap= cv2.VideoCapture(0)
while True:
    ret, frame= video_cap.read()
    col= cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces=face_cap.detectMultiScale(col, scaleFactor=1.1, minNeighbors=5)
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
    if not ret:
        break
    cv2.imshow('Webcam', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
video_cap.release()
# video_cap= cv2.VideoCapture(0)
#while True:
#    ret, frame= video_cap.read()
#    if not ret:
#        break
#    cv2.imshow('Webcam', frame)
#    if cv2.waitKey(1) & 0xFF == ord('q'):
 #       break
#video_cap.release()     