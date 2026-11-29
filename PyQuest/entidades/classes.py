class Player_status:
    def __init__(self):
        self.name = ""
        self.person = 0
        self.life = 100
        self.damage = 5
        self.money = 0
        self.color = (0, 0, 0)
        self.skill = ""

class Enemy_status:
    def __init__(self):
        self.life = 10
        self.damage = 5
        self.color = (128, 0, 128)
        self.time = 0
        self.level = 1.0

class Npc_status:
    def __init__(self):
        self.name = "Bob"
        self.color = (255, 255, 0)

class Boss_status:
    def __init__(self):
        self.life = 0
        self.damage = 5
        self.color = (128, 0, 128)
        self.time = 0
        self.level = 4.5
        self.ataq1 = False
        self.ataq2 = False

class GameData:
    def __init__(self):
        self.resposta = ""