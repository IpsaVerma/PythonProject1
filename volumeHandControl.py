import cv2
import time
import numpy as np
import HandTrackingModule as htm
import math
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

##########################
wCam, hCam = 640, 480
##########################

cap = cv2.VideoCapture(0)
cap.set(3, wCam)
cap.set(4, hCam)
pTime = 0

detector = htm.HandDetector(detectionCon=0.7)

devices = AudioUtilities.GetSpeakers()
interface = devices.Activate(
    IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
volume = cast(interface, POINTER(IAudioEndpointVolume))
volRange = volume.GetVolumeRange()
minVol = volRange[0]
maxVol = volRange[1]
vol = 0
volBar = 400
volPer = 0

# Pastel colors
thumbColor = (255, 182, 193)      # Light Pink
indexColor = (135, 206, 250)      # Light Sky Blue
centerColor = (144, 238, 144)     # Light Green
textColor = (255, 160, 122)       # Light Salmon

# Gradient line colors
gradientColors = [(255, 192, 203), (255, 218, 185), (255, 255, 102)]  # Pink -> Peach -> Yellow
barColor = (221, 160, 221)        # Plum

def draw_gradient_line(img, start, end, colors):
    x1, y1 = start
    x2, y2 = end
    length = int(math.hypot(x2-x1, y2-y1))
    for i in range(length):
        ratio = i / length
        x = int(x1 + (x2 - x1) * ratio)
        y = int(y1 + (y2 - y1) * ratio)
        color = (
            int(colors[0][0] * (1-ratio) + colors[-1][0] * ratio),
            int(colors[0][1] * (1-ratio) + colors[-1][1] * ratio),
            int(colors[0][2] * (1-ratio) + colors[-1][2] * ratio)
        )
        cv2.circle(img, (x, y), 2, color, cv2.FILLED)

while True:
    success, img = cap.read()
    if not success:
        continue

    img = detector.findHands(img)
    lmList = detector.findPosition(img, draw=True)

    if len(lmList) != 0:
        x1, y1 = int(lmList[4][1]), int(lmList[4][2])
        x2, y2 = int(lmList[8][1]), int(lmList[8][2])
        cx, cy = (x1 + x2)//2, (y1 + y2)//2

        # Draw thumb and index tips
        cv2.circle(img, (x1, y1), 8, thumbColor, cv2.FILLED)
        cv2.circle(img, (x2, y2), 8, indexColor, cv2.FILLED)
        # Draw gradient line
        draw_gradient_line(img, (x1, y1), (x2, y2), gradientColors)
        # Draw center circle
        cv2.circle(img, (cx, cy), 8, centerColor, cv2.FILLED)

        length = math.hypot(x2-x1, y2-y1)

        vol = np.interp(length, [43, 160], [minVol, maxVol])
        volBar = np.interp(length, [43, 160], [400, 150])
        volPer = np.interp(length, [43, 160], [0, 100])

        volume.SetMasterVolumeLevel(vol, None)

        if length < 50:
            cv2.circle(img, (cx, cy), 8, centerColor, cv2.FILLED)

    # Draw semi-transparent pastel volume bar
    overlay = img.copy()
    cv2.rectangle(overlay, (50, 150), (85, 400), barColor, 2)
    cv2.rectangle(overlay, (50, int(volBar)), (85, 400), barColor, cv2.FILLED)
    alpha = 0.5
    cv2.addWeighted(overlay, alpha, img, 1 - alpha, 0, img)

    # Heading at the top
    cv2.putText(img, ' Hand Volume Controller', (80, 30),
                cv2.FONT_HERSHEY_PLAIN, 2, (255, 182, 193), 2)

    cv2.putText(img, f'VOL: {int(volPer)}%', (40, 450),
                cv2.FONT_HERSHEY_PLAIN, 2, textColor, 2)

    cTime = time.time()
    fps = 1 / (cTime - pTime) if pTime != 0 else 0
    pTime = cTime

    cv2.putText(img, f'FPS: {int(fps)}', (40, 70),
                cv2.FONT_HERSHEY_PLAIN, 2, textColor, 2)

    cv2.imshow("Img", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
