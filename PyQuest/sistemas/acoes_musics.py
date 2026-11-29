import pygame, threading
musica_atual = "none"

def musicas(musica):
    global musica_atual

    if(musica == musica_atual):
        pass
    else:
        musica_atual = musica
        pygame.mixer.music.load(musica)
        pygame.mixer.music.set_volume(0.3)
        pygame.mixer.music.play(-1)


def musica_menu():
    musicas("utilidades/assets/sounds/SwitchWithMeTheme.ogg")

def musica_ambiente():
    musicas("utilidades/assets/sounds/PitcherPerfectTheme.ogg")

def musica_boss():
    musicas("utilidades/assets/sounds/HaroldParanormalInstigatorTheme.ogg")

def som_ataque():
    som = pygame.mixer.Sound("utilidades/assets/sounds/ataque.ogg")
    som.set_volume(0.2)
    
    threading.Timer(0.3, som.play).start()

def som_interacao():
    som = pygame.mixer.Sound("utilidades/assets/sounds/interagir.ogg")
    som.set_volume(0.2)
    
    threading.Timer(0.3, som.play).start()

def som_movimento():
    som = pygame.mixer.Sound("utilidades/assets/sounds/mover.ogg")
    som.set_volume(0.1)

    threading.Timer(0.3, som.play).start()

def som_aprimoramento():
    som = pygame.mixer.Sound("utilidades/assets/sounds/aprimoramento.ogg")
    som.set_volume(0.2)
        
    threading.Timer(0.2, som.play).start()

