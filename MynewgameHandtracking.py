import cv2
#import mediapipe as mp
import time
import HandTrackingModule as htm

pTime = 0
cTime = 0
cap = cv2.VideoCapture(0)
detector = htm.HandDetector()

detector = htm.HandDetector(detectionCon=0.8)

while True:
    success, img = cap.read()
    if not success:
        break

    img = detector.findHands(img)
    lmList= detector.findPosition(img)
    if len(lmList) != 0:
        print(lmList[4])

        # FPS calculation
    cTime = time.time()
    fps = 1 / (cTime - pTime) if (cTime - pTime) != 0 else 0
    pTime = cTime

    cv2.putText(img, f'FPS: {int(fps)}', (10, 70),
                cv2.FONT_HERSHEY_PLAIN, 3, (255, 255, 255), 3)

    cv2.imshow("Hand Tracking", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break