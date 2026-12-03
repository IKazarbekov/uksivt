# ИМПОРТ
from ursina import Audio, Button, Text, Entity, Ursina, window, camera, color, curve, invoke, time, Vec3
import random, math
from ursina import Sequence, Func, Wait
app = Ursina()
#window.size = (600, 300)
Text.default_font = 'font.ttf'

# Текстуры
cab_images = {
    'cab0': 'cab0.png',
    'cab1': 'cab1.jpeg',
    'cab1_l': 'cab1_l.jpeg',
    'cab1_d': 'cab1_d.png',
}
cam_images = {
    'cam1_1': 'cam1_1.png',
    'cam1_2': 'cam1_2.png',
    'cam1_3': 'cam1_3.png',
    'cam2_1': 'cam2_1.png',
    'cam2_2': 'cam2_2.png',
    'cam2_3': 'cam2_3.png',
    'cam3_1': 'cam3_1.png',
    'cam3_2': 'cam3_2.png',
    'cam3_3': 'cam3_3.png',
}

# -------------------- ЗВУКИ --------------------
cab_sound = Audio('cab.mp3', loop=True, autoplay=False, volume=0.5)
menu_sound = Audio('menu.mp3', loop=True, autoplay=True, volume=1)
tv_sound = Audio('tv.mp3', loop=False, autoplay=False, volume=0.3)
door_sound = Audio('door.mp3', autoplay=False)
light_sound = Audio('light.mp3', autoplay=False, loop=True)
warning_e1_sound = Audio('warning_e1.mp3', autoplay=False, loop=True)
power_sound = Audio('power.mp3', autoplay=False)
set_light_sound = Audio('set_light.mp3', autoplay=False)

# -------------------- СОСТОЯНИЕ ИГРЫ --------------------
is_game = False
tablet_open = False
tablet_animating = False
is_game = False
status_enemy_shadow = 0
is_light_cab2 = False
is_door_cab2 = False
cab_index = 0
cab_moving = False
is_end = False
timer_end = 0
rnd = random.Random()
timer_enemy = 0
PROB_SHADOW_ENEMY = 1
status_shadow_enemy = 0
PROB_LIGHT_ENEMY = 16
status_a_light_enemy = 0
status_b_light_enemy = 0
PROB_BANDIT_ENEMY = 6
status_bandit_enemy = 0
status_bendit_fear_enemy = 0
power = 100
second = 0
current_cam = 'cam1_1'
night = 1
cam_lights = {
    'cam1_1': False,
    'cam1_2': False,
    'cam1_3': False,
    'cam2_1': False,
    'cam2_2': False,
    'cam2_3': False,
    'cam3_1': False,
    'cam3_2': False,
    'cam3_3': False
}
cam_buttons = {
    'cam1_1': None,
    'cam1_2': None,
    'cam1_3': None,
    'cam2_1': None,
    'cam2_2': None,
    'cam2_3': None,
    'cam3_1': None,
    'cam3_2': None,
    'cam3_3': None
}

# -------------------- ГЛАВНОЕ МЕНЮ --------------------
start_screen = Entity(parent=camera.ui)
start_im = Entity(parent=start_screen,model='quad',texture='menu.jpg',scale=(camera.aspect_ratio, 1),z=1)
title = Text('Пять ночей в УКСИВТ',parent=start_screen,position=(0, 0.2),color=color.white,origin=(0, 0),scale=4)
cam_lagi = Entity(parent=start_screen,model='quad',texture='lagi.jpg',scale=(camera.aspect_ratio, 2),z=0.9, alpha=0.1)
Sequence(
    Func(setattr, cam_lagi, 'position', (0, 0.1)), Wait(0.1),
    Func(setattr, cam_lagi, 'position', (0, 0)), Wait(0.1),
    Func(setattr, cam_lagi, 'position', (0, -0.1)), Wait(0.1),
    loop=True
).start()
def play():
    start_screen.enabled = False
    title_menu.enabled = True
    info.text = 'Ночь 1'
    menu_sound.stop()
play_button = Button(text='Играть',parent=start_screen,on_click=play,scale=(0.2, 0.1))

# -------------------- ИНТРО МЕНЮ ПЕРЕД ИГРОЙ --------------------
title_menu = Entity(parent=camera.ui)
title_menu.enabled = False
info = Text('---',parent=title_menu,position=(0, 0.2),scale=4,origin=(0, 0),color=color.white,)
def begin():
    global is_game
    title_menu.enabled = False
    start_screen.enabled = False
    cab_screen.enabled = True
    info_screen.enabled = True
    is_game = True
    menu_sound.stop()
    cab_sound.play()
begin_button = Button(text='Нажмите, чтобы начать',parent=title_menu,position=(0, 0),on_click=begin,scale=2)

# -------------------- ИНФОМРАЦИЯ НА ЭКРАНЕ ----------------------
info_screen = Entity(parent=camera.ui, enabled=False)
power_tx = Text('', parent=info_screen, origin=(1,0.5), position=(1,-0.4), scale=2)
time_tx = Text('', parent=info_screen, origin=(-1,0.5), position=(-1,0.4), scale=3)

# -------------------- КАБИНЕТ --------------------
cab_screen = Entity(parent=camera.ui, enabled=False)
cab_views = Entity(parent=cab_screen)
cam_bt = Button(text='КАМЕРЫ / SPACE',parent=cab_screen,position=(0, -0.43),scale=(0.28, 0.09))
cab0_im = Entity(parent=cab_views,model='quad',texture='cab0.png',scale=(camera.aspect_ratio, 1),position=(0, 0, 1))
cab1_im = Entity(parent=cab_views,model='quad',texture='cab1.jpeg',scale=(camera.aspect_ratio, 1),position=(camera.aspect_ratio, 0, 1))
def click_light_cab1():
    global is_light_cab2
    if is_door_cab2 or power < 0: return
    is_light_cab2 = not is_light_cab2
    set_light_sound.play()
    if is_light_cab2:
        cab1_im.texture = cab_images["cab1_l"]
        light_sound.play()
    else:
        cab1_im.texture = cab_images["cab1"]
        light_sound.stop()
light_bt = Button(text='',parent = cab1_im,position = (0.3, 0.15),scale=0.2,on_click = click_light_cab1)
def click_door_cab2():
    global is_door_cab2
    if is_light_cab2 or power < 0: return
    is_door_cab2 = not is_door_cab2
    if is_door_cab2: cab1_im.texture = cab_images["cab1_d"]
    else: cab1_im.texture = cab_images["cab1"]
    door_sound.play()
door_bt = Button(text='',parent = cab1_im,position = (0.3, 0),scale=0.2,on_click = click_door_cab2)
def finish_cab_move():
    global cab_moving
    cab_moving = False
    btn_cab_left.enabled = cab_index == 1
    btn_cab_right.enabled = cab_index == 0
def cab_right():
    global cab_index, cab_moving
    if cab_index == 0 and not cab_moving:
        cam_bt.enabled = False
        cab_moving = True
        cab_index = 1
        btn_cab_left.enabled = False
        btn_cab_right.enabled = False
        cab_views.animate_x(
            -camera.aspect_ratio,
            duration=0.5,
            curve=curve.in_out_quad
        )
        invoke(finish_cab_move, delay=0.5)
def cab_left():
    global cab_index, cab_moving
    if cab_index == 1 and not cab_moving:
        cam_bt.enabled = True
        cab_moving = True
        cab_index = 0
        btn_cab_left.enabled = False
        btn_cab_right.enabled = False
        cab_views.animate_x(
            0,
            duration=0.5,
            curve=curve.in_out_quad
        )
        invoke(finish_cab_move, delay=0.5)
btn_cab_right = Button(
    parent=cab_screen,
    text='▶',
    position=(camera.aspect_ratio / 2 - 0.08, 0, -2),
    scale=(0.08, 0.12),
    color=color.dark_gray,
    on_click=cab_right
)
btn_cab_left = Button(
    parent=cab_screen,
    text='◀',
    position=(-camera.aspect_ratio / 2 + 0.08, 0, -2),
    scale=(0.08, 0.12),
    color=color.dark_gray,
    on_click=cab_left,
    enabled=False
)

# -------------------- ЭКРАН КАМЕР --------------------
cam_screen = Entity(parent=camera.ui, enabled=False)
cam_screen.y = 0
cam_im = Entity(parent=cam_screen,model='quad',texture=cam_images['cam1_1'],scale=(camera.aspect_ratio, 1),z=1)
cam_lagi = Entity(parent=cam_screen,model='quad',texture='lagi.jpg',scale=(camera.aspect_ratio, 2),z=0.9, alpha=0.1)
Sequence(
    Func(setattr, cam_lagi, 'position', (0, 0.1)), Wait(0.1),
    Func(setattr, cam_lagi, 'position', (0, 0)), Wait(0.1),
    Func(setattr, cam_lagi, 'position', (0, -0.1)), Wait(0.1),
    loop=True
).start()
cam_light_bt = Button('Свет: Выкл', parent=cam_screen, position=(0, 0.4), scale=(0.15, 0.05))
def change_cam(cam_name):
    def changer():
        global current_cam
        current_cam = cam_name
        cam_light_bt.text = 'Свет: ' + ('Вкл' if cam_lights[cam_name] else 'Выкл')
        if cam_name not in cam_images:
            return
        original_color = cam_im.color
        original_pos = cam_im.position
        original_scale = cam_im.scale
        def glitch_step():
            if not cam_screen.enabled:
                return
            cam_im.color = color.rgba(
                random.randint(100, 255),
                random.randint(100, 255),
                random.randint(100, 255),
                255
            )
            cam_im.x = original_pos.x + random.uniform(-0.03, 0.03)
            cam_im.y = original_pos.y + random.uniform(-0.02, 0.02)
            cam_im.scale = (
                original_scale.x * random.uniform(0.97, 1.03),
                original_scale.y * random.uniform(0.97, 1.03)
            )

        def finish():
            if cam_lights[cam_name]: cam_im.texture = cam_images[cam_name]
            else: cam_im.texture = 'cam_n.jpg'
            cam_im.color = original_color
            cam_im.position = original_pos
            cam_im.scale = original_scale
            tv_sound.stop()

        tv_sound.stop()
        tv_sound.play()
        for i in range(10):
            invoke(glitch_step, delay=i * 0.05)
        invoke(finish, delay=0.5)
    return changer
def finish_tablet_open():
    global tablet_animating
    tablet_animating = False
def close_tablet_finished():
    global tablet_animating
    cam_screen.enabled = False
    cam_screen.y = 0
    cab_screen.enabled = True
    tablet_animating = False
def toggle_tablet():
    global tablet_open, tablet_animating
    if not is_game or tablet_animating or power == -1:
        return
    tablet_animating = True
    tablet_open = not tablet_open
    if tablet_open:
        cab_screen.enabled = False
        cam_screen.enabled = True
        cam_screen.y = -1.15
        change_cam('cam1_1')()
        cam_screen.animate_y(0, duration=0.3, curve=curve.out_cubic)
        invoke(finish_tablet_open, delay=0.3)
    else:
        cam_screen.animate_y(-1.15, duration=0.3, curve=curve.in_cubic)
        invoke(close_tablet_finished, delay=0.3)
def to_cam():
    if not tablet_open:
        toggle_tablet()
def to_cab():
    if tablet_open:
        toggle_tablet()
cam_bt.on_click=toggle_tablet
def change_light(cam_name = None, is_cam: bool = True):
    global status_bendit_fear_enemy
    if cam_name is None: cam_name = current_cam
    cam_lights[cam_name] = not cam_lights[cam_name]
    cam_buttons[cam_name].color = color.yellow if cam_lights[cam_name] else color.black
    cam_buttons[cam_name].text_color = color.black if cam_lights[cam_name] else color.white
    if is_cam:
        cam_light_bt.text = 'Свет: ' + 'Вкл' if cam_lights[cam_name] else 'Выкл'
        if cam_lights[cam_name]: cam_im.texture = cam_images[cam_name]
        else: cam_im.texture = 'cam_n.jpg'
        set_light_sound.play()
    # enemy bandit
    if cam_name == 'cam2_' + str(status_bandit_enemy):
        status_bendit_fear_enemy += 1

# -------------------- КНОПКИ В ПЛАНШЕТЕ --------------------
cab_bt = Button(
    text='В кабинет',
    parent=cam_screen,
    position=(0, -0.45),
    scale=(0.2, 0.08),
    on_click=to_cab,
)
map_im = Entity(
    parent=cam_screen,
    model='quad',
    texture='map.png',
    position=(0.63, 0.15),
    scale=(0.5, 0.65)
)
floor1_tx = Text('Этаж 1', parent=cam_screen, position=(0.77, -0.18))
floor2_tx = Text('Этаж 2', parent=cam_screen, position=(0.67, -0.18))
cam_buttons = {
    'cam1_1': Button('1-1', parent=cam_screen, position=(0.83, 0.03), scale=(0.10, 0.05), on_click=change_cam('cam1_1')),
    'cam1_2': Button('1-2', parent=cam_screen, position=(0.83, -0.03), scale=(0.10, 0.05), on_click=change_cam('cam1_2')),
    'cam1_3': Button('1-3', parent=cam_screen, position=(0.83, -0.1), scale=(0.10, 0.05), on_click=change_cam('cam1_3')),
    'cam2_1': Button('2-1', parent=cam_screen, position=(0.44, 0.36), scale=(0.10, 0.05), on_click=change_cam('cam2_1')),
    'cam2_2': Button('2-2', parent=cam_screen, position=(0.73, 0.3), scale=(0.10, 0.05), on_click=change_cam('cam2_2')),
    'cam2_3': Button('2-3', parent=cam_screen, position=(0.73, -0.1), scale=(0.10, 0.05), on_click=change_cam('cam2_3')),
    'cam3_1': Button('3-1', parent=cam_screen, position=(0.44, 0.4), scale=(0.10, 0.05), on_click=change_cam('cam3_1')),
    'cam3_2': Button('3-2', parent=cam_screen, position=(0.57, 0.3), scale=(0.10, 0.05), on_click=change_cam('cam3_2')),
    'cam3_3': Button('3-3', parent=cam_screen, position=(0.57, -0.1), scale=(0.10, 0.05), on_click=change_cam('cam3_3'))
}
floor3_tx = Text('Этаж 3', parent=cam_screen, position=(0.57, -0.18))
you = Button(text='ВЫ',parent=cam_screen,position=(0.83, -0.15),scale=(0.10, 0.05))
cam_light_bt.on_click = change_light

# Экран концовки
end_screen = Entity(parent=camera.ui)
end_im = Entity(parent = end_screen, model = 'quad', texture = 'end1_e1.jpg',
    scale = (camera.aspect_ratio, 1), enabled = False)
end_tx = Text(parent=end_screen, text='КОНЕЦ', scale=3, alpha=0.0)

# Экран победы
win_screen = Entity(parent=camera.ui, model='quad', color=color.black, alpha=0, enabled=False, scale=5)
Text('07:00', parent = win_screen, scale=1)

def reset():
    global is_game, tablet_open, is_light_cab2, is_door_cab2, cab_index, power, second
    global status_a_light_enemy, status_bandit_enemy, status_enemy_shadow, PROB_BANDIT_ENEMY, PROB_LIGHT_ENEMY, PROB_SHADOW_ENEMY
    win_screen.enabled = False
    win_screen.alpha = 1
    info_screen.enabled = False
    cab_screen.enabled = False
    cam_screen.enabled = False
    start_screen.enabled = True
    is_game = False
    tablet_open = False
    is_game = False
    status_enemy_shadow = 0
    status_bandit_enemy = 0
    status_a_light_enemy = 0
    is_light_cab2 = False
    is_door_cab2 = False
    cab_index = 0
    power = 100
    second = 0
    play_button.text = f'Играть - Ночь {night}'
    match night:
        case 1:
            PROB_BANDIT_ENEMY = 4
            PROB_LIGHT_ENEMY = 0
            PROB_SHADOW_ENEMY = 1
        case 2:
            PROB_BANDIT_ENEMY = 7
            PROB_LIGHT_ENEMY = 2
            PROB_SHADOW_ENEMY = 4
def finish_e1():
    global is_end, status_end, is_game
    end_im.enabled = True
    end_im.texture = 'end1_e1.jpg'
    cab_screen.enabled = False
    cam_screen.enabled = False
    Audio('end_e1.mp3', auto_destroy = True, loop = False)
    is_game = False
    is_end = True
    status_end = 0
def finish_e2():
    global is_end, status_end, is_game
    end_im.enabled = True
    end_im.texture = 'end_e2.jpg'
    cab_screen.enabled = False
    cam_screen.enabled = False
    Audio('end_e1.mp3', auto_destroy = True, loop = False)
    is_game = False
    is_end = True
    status_end = 0
def finish_e3():
    global is_end, status_end, is_game
    end_im.enabled = True
    end_im.texture = 'end_e3.jpg'
    cab_screen.enabled = False
    cam_screen.enabled = False
    Audio('end_e1.mp3', auto_destroy = True, loop = False)
    is_game = False
    is_end = True
    status_end = 0
def update_end():
    global timer_end, is_end
    timer_end += time.dt
    if timer_end > 5:
        is_end = False
        start_screen.enabled = True
        end_screen.enabled = False
    if timer_end < 1:
        # Эффект скримера
        end_im.x = random.uniform(-0.15, 0.15)
        end_im.y = random.uniform(-0.15, 0.15)
        # Резкое увеличение
        end_im.scale += Vec3(1, 1, 1) * time.dt * 0.8
        end_im.alpha = 1
    else:
        # Убираем скример
        end_im.enabled = False
        # Показываем надпись END
        end_tx.enabled = True
        end_tx.alpha = min(1, end_tx.alpha + time.dt * 2)
def update():
    global timer_enemy, status_shadow_enemy, power, second, is_game, status_a_light_enemy, status_b_light_enemy, status_bandit_enemy
    global status_bendit_fear_enemy, night
    if is_game:
        # power and time
        if power > 0:
            power_tx.text = f"ЭНЕРГИЯ: {power:.2f}%"
            power -= 0.01 * time.dt
            if is_door_cab2 or is_light_cab2: power -= 0.1 * time.dt
            if tablet_open: power -= 0.1 * time.dt
            for is_light in cam_lights.values(): 
                if is_light: power -= 0.05 * time.dt 
        elif power > -1:
            if tablet_open: toggle_tablet()
            power = -1
            cab_images['cab0'] = 'cab0_n.png'
            cab_images['cab1'] = 'cab1_n.png'
            cab0_im.texture = 'cab0_n.png'
            cab1_im.texture = 'cab1_n.png'
            power_sound.play()
            power_tx.text = 'ЭНЕРГИЯ: 0%'
        hour, minute = str(math.floor((second // 60))), str(math.floor((second % 60)))
        if len(hour) == 1: hour = '0' + hour
        if len(minute) == 1: minute = '0' + minute
        time_tx.text = f"{hour}:{minute}"
        second += time.dt      
        if second > 6 * 60:
            is_game = False
            win_screen.enabled = True
            if win_screen.alpha < 0.6: win_screen.alpha += 0.5 * time.dt
            else: win_screen.alpha += 0.05 * time.dt
            if  win_screen.alpha > 0.9:
                night = 2
                reset()

        # enemies
        timer_enemy += time.dt
        if timer_enemy >= 1:

            # Shadow
            if rnd.randint(0, 20 - PROB_SHADOW_ENEMY) == 0 and PROB_SHADOW_ENEMY != 0:
                status_shadow_enemy += 1
            if status_shadow_enemy >= 4:
                if is_light_cab2:
                    status_shadow_enemy += 5
                elif is_door_cab2:
                    status_shadow_enemy = -10
                elif status_shadow_enemy > 10:
                    finish_e1()

            # Light
            if rnd.randint(0, 20 - PROB_LIGHT_ENEMY) == 0 and PROB_LIGHT_ENEMY != 0:
                if status_a_light_enemy == 0:
                    status_a_light_enemy = rnd.randint(2, 3)
                    status_b_light_enemy = rnd.randint(1, 3)
                elif status_a_light_enemy > 0:
                    match rnd.randint(0, 4):
                        case 0: 
                            if status_a_light_enemy > 2: status_a_light_enemy -= 1
                        case 1:
                            if status_a_light_enemy < 3: status_a_light_enemy += 1
                        case 2:
                            if status_b_light_enemy > 1: status_b_light_enemy -= 1
                        case 3:
                            if status_b_light_enemy > 1: status_b_light_enemy -= 1
                else:
                    status_a_light_enemy -= 1
                    if status_a_light_enemy < 3:
                        finish_e2()
                if status_a_light_enemy > 0:
                    cam_name = f'cam{status_a_light_enemy}_{status_b_light_enemy}'
                    if not cam_lights[cam_name]: change_light(cam_name, False)
            if status_a_light_enemy > 0 and not cam_lights[f'cam{status_a_light_enemy}_{status_b_light_enemy}']:
                status_a_light_enemy = -1

            # Bandit
            if rnd.randint(0, 20 - PROB_BANDIT_ENEMY) == 0 and PROB_BANDIT_ENEMY != 0:
                status_bandit_enemy += 1
                change_cam(current_cam)()
                if status_bandit_enemy > 5:
                    finish_e3()
            if status_bendit_fear_enemy > 10:
                status_bandit_enemy -= 1
                status_bendit_fear_enemy = 0
                change_cam(current_cam)()

            # VISIBILITY

            # Cab 1
            if status_shadow_enemy == 3: cab0_im.texture = 'camb0_0e.png'
            else: cab0_im.texture = cab_images['cab0']

            # Cab 2
            if status_shadow_enemy == 4: 
                warning_e1_sound.play()
                cab_images["cab1_l"] = 'cab1_le1.jpeg'
            else: cab_images["cab1_l"] = 'cab1_l.jpeg'

            # Image 1_2
            if status_shadow_enemy == 1: cam_images["cam1_2"] = "cam1_2e.png"
            else: cam_images["cam1_2"] = "cam1_2.png"

            # Image 1_3
            if status_shadow_enemy == 2: cam_images["cam1_3"] = "cam1_3e.png"
            else: cam_images["cam1_3"] = "cam1_3.png"

            # Image 2_1
            if status_bandit_enemy == 1: cam_images["cam2_1"] = "cam2_1_e3.png"
            else: cam_images["cam2_1"] = "cam2_1.png"

            # Image 2_2
            if status_bandit_enemy == 2: cam_images["cam2_2"] = "cam2_2_e3.png"
            else: cam_images["cam2_2"] = "cam2_2.png"

            # Image 2_3
            if status_bandit_enemy == 3: cam_images["cam2_3"] = "cam2_3_e3.png"
            else: cam_images["cam2_3"] = "cam2_3.png"

            timer_enemy = 0
            print(f"Shadow: {status_shadow_enemy}; Bandit: {status_bandit_enemy},{status_bendit_fear_enemy}; Light: {status_a_light_enemy},{status_b_light_enemy}; Camera: {current_cam}")
    if is_end: update_end()
# -------------------- УПРАВЛЕНИЕ И ЭНЕРГИЯ --------------------
def input(key):
    if key == 'space' and cab_index == 0:
        toggle_tablet()

reset()
app.run()