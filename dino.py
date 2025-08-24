import cv2
import mediapipe as mp
import time
import pyautogui

mpHands = mp.solutions.hands
hands=mpHands.Hands()
mpDraw=mp.solutions.drawing_utils

tipIds = [4, 8, 12, 16, 20]

cap=cv2.VideoCapture(0)
while True:
    success,frame=cap.read()
    imgRGB=cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
    results=hands.process(imgRGB)

    lmList=[]

    if results.multi_hand_landmarks:
        hand_landmark=results.multi_hand_landmarks[0]
        mpDraw.draw_landmarks(frame,hand_landmark, mpHands.HAND_CONNECTIONS)

        h, w, c = frame.shape
        for id, lm in enumerate(hand_landmark.landmark):
            cx, cy = int(lm.x * w), int(lm.y * h)
            lmList.append((id, cx, cy))

        fingers = []
        if len(lmList) != 0:
            if lmList[tipIds[0]][1] > lmList[tipIds[0] - 1][1]:
                fingers.append(1)
            else:
                fingers.append(0)
            for id in range(1, 5):
                if lmList[tipIds[id]][2] < lmList[tipIds[id] - 2][2]:
                    fingers.append(1)
                else:
                    fingers.append(0)
            total = fingers.count(1)
            action =None
            if total==1:
                pyautogui.keyDown('up')
                print('jump')
                action='JUMP'

            if action:
                h, w, c = frame.shape
                cv2.putText(frame, action, (50, int(h * 0.1)), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 5)

    cv2.imshow('frame',frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break



