import cv2
import winsound
import tkinter as tk
from tkinter import messagebox

# initialize human detector
hog = cv2.HOGDescriptor()
hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())

cap = cv2.VideoCapture(0)

alert_triggered = False   # prevents repeated popups

while True:
    ret, frame = cap.read()
    if not ret:
        break

    boxes, weights = hog.detectMultiScale(frame, winStride=(8,8))
    people_count = len(boxes)

    for (x, y, w, h) in boxes:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)

    if people_count <= 3:
        level = "NORMAL"
        color = (0,255,0)
        alert_triggered = False

    elif people_count <= 7:
        level = "WARNING"
        color = (0,255,255)

    else:
        level = "CRITICAL"
        color = (0,0,255)

        if not alert_triggered:
            winsound.Beep(1200, 200)   # short beep

            root = tk.Tk()
            root.withdraw()

            messagebox.showwarning(
                "Crowd Alert",
                "CRITICAL CROWD LEVEL!\n\nAlert sent to Headquarters and Control Room."
            )

            root.destroy()
            alert_triggered = True

    cv2.putText(frame,f"People: {people_count}",(20,40),
                cv2.FONT_HERSHEY_SIMPLEX,1,color,2)

    cv2.putText(frame,f"Crowd Level: {level}",(20,80),
                cv2.FONT_HERSHEY_SIMPLEX,1,color,2)

    cv2.imshow("ICDPS Crowd Detection",frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()