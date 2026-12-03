import main5_cam
from main5_cam import *
from ursina import *
import main4_cab
import main2_res
import main3_menu
import random

# Состояние
is_end = False
timer_end = 0

# Экран концовки
end_screen = Entity(parent=camera.ui)
end_im = Entity(parent = end_screen, model = 'quad', texture = 'end1_e1.jpg',
    scale = (camera.aspect_ratio, 1), enabled = False)
end_tx = Text(parent=end_screen, text='КОНЕЦ', scale=3, alpha=0.0)

# Закончить конец врагом - тенью
def finish_e1():
    global is_end, status_end
    end_im.enabled = True
    main4_cab.cab_screen.enabled = False
    Audio('end_e1.mp3', auto_destroy = True, loop = False)
    main2_res.is_game = False
    is_end = True
    status_end = 0

def update_end():
    global timer_end, is_end
    timer_end += time.dt
    if timer_end > 5:
        is_end = False
        main3_menu.start_screen.enabled = True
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