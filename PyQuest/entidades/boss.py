import pygame

def atualizar_boss(game):
    gate_center = pygame.Rect(200, 0, 100, 5)
    pygame.draw.rect(game.window, (255, 255, 255), gate_center)

    if game.Player.colliderect(gate_center):
        print("\033[91mMate o boss primeiro!\033[0m")
        game.Player.move_ip(0, 50)