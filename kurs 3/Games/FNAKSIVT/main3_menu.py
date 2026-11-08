# МОДУЛЬ 3 - ГЛАВНОЕ МЕНЮ и ИНТРО МЕНЮ
from ursina import *
from main2_res import *
import main2_res

# -------------------- ГЛАВНОЕ МЕНЮ --------------------
start_screen = Entity(parent=camera.ui)
start_im = Entity(
    parent=start_screen,
    model='quad',
    texture='menu.png',
    scale=(camera.aspect_ratio, 1),
    z=1
)
title = Text(
    '',#'Пять ночей в УКСИВТ',
    parent=start_screen,
    position=(0, 0.2),
    color=color.white,
    origin=(0, 0),
    scale=4
)
def play():
    start_screen.enabled = False
    title_menu.enabled = True
    info.text = 'Ночь 1'
    menu_sound.stop()
play_button = Button(
    text='Играть',
    parent=start_screen,
    on_click=play,
    scale=(0.2, 0.1)
)
# -------------------- ИНТРО МЕНЮ ПЕРЕД ИГРОЙ --------------------
title_menu = Entity(parent=camera.ui)
title_menu.enabled = False
info = Text(
    '---',
    parent=title_menu,
    position=(0, 0.2),
    scale=4,
    origin=(0, 0),
    color=color.white,
)
def begin():
    title_menu.enabled = False
    start_screen.enabled = False

    main2_res.menu_sound.stop()
    main2_res.cab_sound.play()
begin_button = Button(
    text='Нажмите, чтобы начать',
    parent=title_menu,
    position=(0, 0),
    on_click=begin,
    scale=2,
)