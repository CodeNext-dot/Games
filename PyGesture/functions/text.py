import cv2
from cvzone.HandTrackingModule import HandDetector

# coloca um texto na tela
def tela_texto(text, project):
    cv2.rectangle(
        project.frame,
        (0, 20),
        (project.frame.shape[1], 60),
        (0, 0, 0),
        -1
    )

    cv2.putText(
        project.frame,
        text,
        (50, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        2
    )

def tela_texto_IA(text, project):
    cv2.rectangle(
        project.frame,
        (45, 70),
        (250, 120),
        (0, 0, 0),
        -1
    )

    cv2.putText(
        project.frame,
        text,
        (50, 100),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        2
    )