import cv2
import mediapipe as mp
import time

cap = cv2.VideoCapture(0)

mpHands = mp.solutions.hands
hands = mpHands.Hands()
mpDraw = mp.solutions.drawing_utils

pTime = 0  # fps ke liye

while True:
    success, img = cap.read()
    if not success:
        break

    imgRBG = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(imgRBG)

    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            for id, lm in enumerate(handLms.landmark):
                print(id,lm)
                h, w, c = img.shape
                cx, cy = int(lm.x * w), int(lm.y * h) #givecx and cy position
                print(cx, cy)


                #if id==0:
                    #cv2.circle(img, (int(cx), int(cy)), 25, (255, 0, 0), cv2.FILLED)
                #if id == 4:
                cv2.circle(img, (int(cx), int(cy)), 5, (255, 0, 0), cv2.FILLED)
            mpDraw.draw_landmarks(img, handLms, mpHands.HAND_CONNECTIONS)  # 👈 fixed

    cTime = time.time()
    fps = 1 / (cTime - pTime)   # ye bhi galat tha, cTime - cTime likh diya tha
    pTime = cTime

    cv2.putText(img, str(int(fps)), (10, 70),
                cv2.FONT_HERSHEY_PLAIN, 3, (255, 255, 255), 3)

    cv2.imshow("Hand Tracking", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
