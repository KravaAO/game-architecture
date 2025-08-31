from pygame import *

init()
mixer.init()
WIDTH = 1000
HEIGHT = 600
window_size = WIDTH, HEIGHT
window = display.set_mode(window_size)
clock = time.Clock()

# --- КАРТИНКИ ---
BG_SKY = image.load('assets/images/backgrounds/parallax-mountain-bg.png')
BG_SKY = transform.scale(BG_SKY, window_size)

BG_MONTAIN_FAR = transform.scale(image.load('assets/images/backgrounds/parallax-mountain-montain-far.png'), window_size)

# --- ЗВУКИ ---
mixer.music.load('assets/musics/awesomeness.wav')
mixer.music.set_volume(0.1)

CLICK_SOUND = mixer.Sound('assets/sounds/MenuSelectionClick.wav')

# -- ШРИФТИ --
MAIN_FONT = font.Font('assets/fonts/alagard_by_pix3m-d6awiwp.ttf', 50)
WELCOME_TO_THE_GAME_TEXT = MAIN_FONT.render('Welcome to the game', 1, 'black')