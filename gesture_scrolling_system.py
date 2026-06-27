
import cv2
import pyautogui

cap=cv2.VideoCapture(0)

print("U=scroll up D=scroll down Q=quit")

while True:
    ok,frame=cap.read()

    if not ok:
        break

    cv2.imshow("Gesture Scroll Demo",frame)

    k=cv2.waitKey(1)

    if k==ord("u"):
        pyautogui.scroll(300)

    elif k==ord("d"):
        pyautogui.scroll(-300)

    elif k==ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
