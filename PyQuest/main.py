# bibliotecas
import pygame, threading, random
import sistemas.acoes_player as player_actions
import sistemas.prompt_acoes as action_prompt
import sistemas.acoes_musics as action_music
import entidades.classes as game_classes
import utilidades.atualizar_window as atualizar

pygame.init()

# variaveis
window = pygame.display.set_mode((500, 600))
clock = pygame.time.Clock()

# classes
resposta_status = game_classes.GameData()

# agrupamento
class Game:
    def __init__(self, window):
        self.window = window
        self.player_status = game_classes.Player_status()
        self.enemy_status = game_classes.Enemy_status()
        self.npc_status = game_classes.Npc_status()
        self.boss_status = game_classes.Boss_status()
        self.Player = pygame.Rect(window.get_width() / 2, window.get_height() - 50, 50, 50)
        self.Enemy = pygame.Rect(random.randrange(50, 451, 50), random.randrange(50, 401, 50), 50, 50)
        self.Npc = pygame.Rect(0, 0, 50, 50)
        self.Boss = pygame.Rect(150, 200, 200, 200)
        self.running = True
game = Game(window)


# função da janela 2
def prompt_acoes():
    action_prompt.receber_input(resposta_status, game.player_status, game)
threading.Thread(target=prompt_acoes, daemon=True).start()

# função principal
while game.running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game.running = False
    
    if resposta_status.resposta:
        for resposta in resposta_status.resposta.split('-'):
            player_actions.receber_resposta(resposta, game)
            atualizar.atualizar_windows(game, True)
        
        resposta_status.resposta = ""
        
    atualizar.atualizar_windows(game)
    clock.tick(60)

pygame.quit()