import pygame
import sistemas.acoes_musics as action_music
import entidades.classes as game_classes

time_tiro = 0
tiro_posicoes = []

def atualizar_boss(game):
    action_music.musica_boss()

    # porta branca do boss
    gate_center = pygame.Rect(200, 0, 100, 5)
    pygame.draw.rect(game.window, (255, 255, 255), gate_center)
    
    if game.Player.colliderect(gate_center):
        print("\033[91mMate o boss primeiro!\033[0m")
        game.Player.move_ip(0, 50)

    game.window.blit(pygame.transform.scale(pygame.image.load("utilidades/assets/imagens/boss.png"), game.Boss.size), game.Boss)

def ataque_boss(game):
    
    def ataque_giratorio():

        boss_acao_temp = [
            [200,75], [200,25], [200,-25],
            [125,-50], [75,-50], [25,-50],
            [-50,-25], [-50,25], [-50,75],
            [-50,125], [-50,175],
            [25,200], [75,200], [125,200],
            [200,175], [200,125]
        ]

        boss_acao = pygame.Rect(
            game.Boss.x + boss_acao_temp[game.boss_status.time][0],
            game.Boss.y + boss_acao_temp[game.boss_status.time][1],
            50,
            50
        )

        game.boss_status.time += 1

        if game.boss_status.time >= len(boss_acao_temp):
            game.boss_status.time = 0

        if boss_acao.colliderect(game.Player) and game.player_status.life > 0:

            action_music.som_ataque()

            print("\033[91mO fogo do boss te acertou! -30 de vida\033[0m")

            game.player_status.life -= 30

            if game.player_status.life <= 0:
                print("\033[91m VOCÊ MORREU \033[0m")
                game.running = False

        game.boss_status.ataq1 = boss_acao

    def ataque_tiro():
        global time_tiro
        global tiro_posicoes

        if time_tiro == 0:
            tiro_posicoes = [[0, game.Player.y]]
            for x in range(50, game.window.get_width(), 50):
                tiro_posicoes.append([x, tiro_posicoes[0][1]])
            tiro_posicoes += [None, None]

        if tiro_posicoes[time_tiro] is not None:

            tiro = pygame.Rect(
                tiro_posicoes[time_tiro][0],
                tiro_posicoes[time_tiro][1],
                50,
                50
            )

            if tiro.colliderect(game.Player) and game.player_status.life > 0:

                action_music.som_ataque()

                print("\033[91mO tiro do boss te acertou! -20 de vida\033[0m")

                game.player_status.life -= 20

                if game.player_status.life <= 0:
                    print("\033[91m VOCÊ MORREU \033[0m")
                    game.running = False

            game.boss_status.ataq2 = tiro
            

        time_tiro += 1

        if time_tiro >= len(tiro_posicoes):
            time_tiro = 0

    # escolher ataque aqui
    ataque_giratorio()
    ataque_tiro()

def ativar_ataque_boss(game):
    if game.boss_status.ataq1:
        game.window.blit(pygame.transform.scale(pygame.image.load("utilidades/assets/imagens/arco_fogo.png"), game.boss_status.ataq1.size), game.boss_status.ataq1)

    if game.boss_status.ataq2:
        game.window.blit(pygame.transform.scale(pygame.image.load("utilidades/assets/imagens/bola_fogo.png"), game.boss_status.ataq2.size), game.boss_status.ataq2)

    