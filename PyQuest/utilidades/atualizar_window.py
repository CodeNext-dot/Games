import pygame, random
import sistemas.acoes_musics as action_music
import entidades.boss as action_boss

def atualizar_windows(game, resposta=False):
    pygame.display.flip()

    if resposta:
        pygame.time.delay(300)

    # chão geral
    if game.enemy_status.level == 1.0:
        game.window.blit(pygame.transform.scale(pygame.image.load("utilidades/assets/imagens/chão_tutorial.jpg").convert(), game.window.get_size()), (0, 0))
    else:
        game.window.blit(pygame.transform.scale(pygame.image.load("utilidades/assets/imagens/chão.jpg").convert(), game.window.get_size()), (0, 0))

    # verifica se player passou para a próxima fase
    if game.Player.y < 0:
        game.Player = pygame.Rect(game.window.get_width() / 2, game.window.get_height() - 50, 50, 50)

        # proximo level
        game.enemy_status.level += 0.5

        # fase normal
        if (game.enemy_status.level % 3 != 0 and game.enemy_status.level % 5 != 0):
            action_music.musica_ambiente()
            game.Enemy = pygame.Rect(random.randrange(50, 451, 50), random.randrange(50, 401, 50), 50, 50)
            game.enemy_status.life = 10 * game.enemy_status.level

        elif game.enemy_status.level % 5 == 0:
            game.enemy_status.life = 0
            game.boss_status.life = 40 * game.enemy_status.level

        # fase do vendedor
        else:
            game.enemy_status.life = 0

        # ativando habilidades
        if(game.player_status.skill == "dinheiro"):
            print("\033[92mHabilidade ativada!  +5.00R$\033[0m")
            action_music.som_aprimoramento()

            game.player_status.money += 5

        elif(game.player_status.skill == "força"):
            print("\033[92mHabilidade ativada! +1 força\033[0m")
            action_music.som_aprimoramento()

            game.player_status.damage += 1

        elif(game.player_status.skill == "vida"):
            print("\033[92mHabilidade ativada! +10 vida\033[0m")
            action_music.som_aprimoramento()

            game.player_status.life += 10

        else:
            pass


    # inimigo, npc e player
    if game.player_status.color == (0, 0, 255):
        game.window.blit(pygame.transform.scale(pygame.image.load("utilidades/assets/imagens/player_azul.png"), game.Player.size), game.Player)
    elif game.player_status.color == (255, 0, 0):
        game.window.blit(pygame.transform.scale(pygame.image.load("utilidades/assets/imagens/player_vermelho.png"), game.Player.size), game.Player)
    elif game.player_status.color == (0, 255, 0):
        game.window.blit(pygame.transform.scale(pygame.image.load("utilidades/assets/imagens/player_verde.png"), game.Player.size), game.Player)
    else:
        pass

    if game.enemy_status.level % 3 == 0:
        game.window.blit(pygame.transform.scale(pygame.image.load("utilidades/assets/imagens/vendedor.png"), game.Npc.size), game.Npc)
    
    elif game.enemy_status.level % 5 == 0 and game.boss_status.life > 0:
        action_boss.atualizar_boss(game)
        action_boss.ativar_ataque_boss(game)

    elif game.enemy_status.life > 0:
        game.window.blit(pygame.transform.scale(pygame.image.load("utilidades/assets/imagens/inimigo.png"), game.Enemy.size), game.Enemy)

    # PORTÕES
    gate_left = pygame.Rect(0, 0, 200, 10)
    gate_right = pygame.Rect(game.window.get_width() - 200, 0, 200, 10)

    pygame.draw.rect(game.window, (139, 69, 19), gate_left)
    pygame.draw.rect(game.window, (139, 69, 19), gate_right)

    # COLISÃO COM OS PORTÕES
    if game.Player.colliderect(gate_left) or game.Player.colliderect(gate_right):
        game.Player.move_ip(0, 50)

    # mostrando a fase
    pygame.display.set_caption(f"PyQuest level: {game.enemy_status.level:.1f}")

    pygame.display.flip()