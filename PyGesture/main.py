# pip install cvzone opencv-python mediapipe requests

import functions.text as FunText
import functions.game_st as funIA
import cv2
from cvzone.HandTrackingModule import HandDetector

class Project():
    def __init__(self):
        self.contador = 0
        self.camera = cv2.VideoCapture(0)
        self.detector = HandDetector(maxHands=2, detectionCon=0.7)
        self.frame = None
        self.play = True
        self.start_game = False

project = Project()

while True:
    ret, project.frame = project.camera.read()
    project.frame = cv2.flip(project.frame, 1)
        
    if not ret:
        break

    project.hands, project.frame = project.detector.findHands(project.frame)

    if project.start_game:
        if project.contador == 0:
            FunText.tela_texto("Prepare sua jogada!", project)
        
        if (len(project.hands) == 0) or project.contador != 0:
            project.contador += 1

            if project.contador < 20:
                FunText.tela_texto(f"3..", project)
            elif project.contador < 40:
                FunText.tela_texto(f"2..", project)
            elif project.contador < 60:
                FunText.tela_texto(f"1..", project)
            elif project.contador < 65:
                FunText.tela_texto(f"JÁ!", project)
            else:
                funIA.game(project)

    if project.play:
        FunText.tela_texto("Prepare-se! Levante as mãos!", project)
        
        if len(project.hands) > 1:
            project.play = False
            project.start_game = True
    
    cv2.imshow("PyGesture", project.frame)

    if cv2.waitKey(16) == 27:
        break

project.camera.release()
cv2.destroyAllWindows()