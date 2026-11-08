# МОДУЛЬ 6 - ЛОГИКА ВРАГОВ И ЗАПУСК
import random as random
from ursina import time
import main6_end
from main6_end import *
import main5_cam
import main4_cab
import main2_res

# Звук
warning_e1_sound = Audio('warning_e1.mp3', autoplay=False, loop=True)

# Logic
rnd = random.Random()
timer_enemy = 0
PROB_SHADOW_ENEMY = 1
status_shadow_enemy = 0
def update():
    global timer_enemy, status_shadow_enemy, cam_images, cab1_im

    if main2_res.is_game:
        timer_enemy += time.dt

        # Active
        if timer_enemy >= 1:

            # Shadow
            prob = rnd.randint(0, PROB_SHADOW_ENEMY)
            if prob == 0:
                status_shadow_enemy += 1

            if status_shadow_enemy >= 4:
                if main4_cab.is_light_cab2:
                    status_shadow_enemy += 1
                    if status_shadow_enemy > 4:
                        main6_end.finish_e1()
                elif main4_cab.is_door_cab2:
                    status_shadow_enemy = -10

            # VISIBILITY

            # Cab 1
            if status_shadow_enemy == 3: cab1_im.texture = 'camb0_0e.png'
            else: cab1_im.texture = 'cab0.png'

            # Cab 2
            if status_shadow_enemy == 4: 
                warning_e1_sound.play()
                cab_images["cab1_l"] = 'cab1_le1.jpeg'
            else: cab_images["cab1_l"] = 'cab1_l.jpeg'

            # Image 1_2
            if status_shadow_enemy == 1: cam_images["cam1_2"] = "cam1_2e.png"
            else: cam_images["cam1_2"] = "cam1_2.png"

            # Image 2_2
            if status_shadow_enemy == 2: cam_images["cam1_3"] = "cam1_3e.png"
            else: cam_images["cam1_3"] = "cam1_3.png"

            timer_enemy = 0
            #print(f"Shadow: {status_shadow}")

    if main6_end.is_end: main6_end.update_end()

# -------------------- УПРАВЛЕНИЕ И ЭНЕРГИЯ --------------------
def input(key):
    if key == 'space' and main4_cab.cab_index == 0:
        main5_cam.toggle_tablet()

app.run()