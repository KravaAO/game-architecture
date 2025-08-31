from entites.player import Player
from settings import *

player = Player((50, 50), (100, 100))
mixer.music.play(-1)

while True:
    for e in event.get():
        if e.type == QUIT:
            quit()
            exit()
        if e.type == MOUSEBUTTONDOWN:
            CLICK_SOUND.play()

    window.fill('sky blue')
    window.blit(BG_SKY, (0, 0))
    window.blit(BG_MONTAIN_FAR, (0, 0))

    window.blit(WELCOME_TO_THE_GAME_TEXT, (250, 200))

    player.update()
    player.move()

    display.update()
    clock.tick(60)
