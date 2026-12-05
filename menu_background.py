import os
import shutil
import cv2

MenuBG = '../Background/GhostBG'

if os.path.exists(MenuBG):
    shutil.rmtree(MenuBG)

os.makedirs(MenuBG)
cap = cv2.VideoCapture('../../Background/GhostBG.mp4')
frame_count = 0

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    cv2.imwrite(f'{MenuBG}/frame{frame_count}.jpg')
    frame_count += 1

cap.release()
cv2.destroyAllWindows()
