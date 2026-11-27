# pip install cvzone opencv-python mediapipe

import cv2
from cvzone.HandTrackingModule import HandDetector

camera = cv2.VideoCapture(0)

detector = HandDetector(
    maxHands=2,
    detectionCon=0.7
)

while True:
    ret, frame = camera.read()

    if not ret:
        break

    hands, frame = detector.findHands(frame)

    # coloca um texto na tela
    def tela_texto(text):
        cv2.putText(
            frame,
            text,
            (50, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

    if hands:
        p_dedos = [hands[0]["lmList"][i][1] for i in [8, 12, 16, 20]]
        m_dedos = [hands[0]["lmList"][i][1] for i in [6, 10, 14, 18]]


        if all(m < p for m, p in zip(m_dedos, p_dedos)):
            tela_texto("pedra")

        elif all(m > p for m, p in zip(m_dedos, p_dedos)):
            tela_texto("papel")

        elif (all(m > p for m, p in zip(m_dedos[:2], p_dedos[:2])) and
            all(m < p for m, p in zip(m_dedos[2:], p_dedos[2:]))):
            tela_texto("tesoura")

    else:
        tela_texto("Aguardando jogador...")

    cv2.imshow("PyGesture", frame)

    if cv2.waitKey(1) == 27:
        break

camera.release()
cv2.destroyAllWindows()