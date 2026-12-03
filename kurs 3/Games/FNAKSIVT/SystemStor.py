import json, os, subprocess
from datetime import time, datetime, timedelta, date
FILE = "game_time.txt"
LOG_FILE = "game_log.txt"

# Функции
def game_on(on: bool):
    flag = "yes" if on else "no"
    subprocess.run
(
        ["net", "user", "Games", f"/active:{flag}"],
        capture_output=True, shell=False
    )
    #subprocess.run(["logoff", "1"], capture_output=True, shell=False)
    
def is_game():
    r = subprocess.run
(
        ["query", "user", "Games"],
        capture_output=True, text=True,
        encoding="cp866", errors="ignore"
    )
    # Если код возврата не 0 — пользователя нет в системе
    if r.returncode != 0:
        return False
    low = r.stdout.lower()
    # Отсекаем отключённые сессии (Disc / Отключ)
    if "disc" in low or "отключ" in low:
        return False
    return True

def log(msg):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(str(msg) + "\n")

t = datetime.now
()
log("===========================================")
log(t)

"""
last_add_date - последний день за который добавляли
minutes - кол-во игровых минут
time_snap - время фиксации в игровом аккаунте, если не в нём то None
"""

# Если нету файла
if not os.path.exists(FILE):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump({"time_snap": None, "minutes": 30, "last_add_date":datetime.now().date().isoformat()}, f, indent=4)
    log("Файл создан")

# Чтение данных
with open(FILE, "r", encoding="utf-8") as f:
    data = json.load(f)
    minutes = data["minutes"]
    last_add_date = date.fromisoformat(data["last_add_date"])
    if data["time_snap"] is None: time_snap = None
    else:
        time_snap = time(hour = data["time_snap"] // 60, minute = data["time_snap"] % 60)
    log("Прочитал файл")
    
# Добавление игровых минут
while last_add_date.day
 < datetime.now
().day:
    log(f"Новый день недели {last_add_date.isoformat()} #{last_add_date.weekday() + 1}/7")
    if last_add_date.weekday() == 6:
        minutes += 300
        log(" Это воскресенье. Добавил 5 часов")
    else:
        minutes += 60
        log(" Это учебный день. Добавил 1 час")
    last_add_date = last_add_date + timedelta(days=1)
    
# Если игровой аккаунт активен
if is_game():
    log("Игровой аккаунт активен")
    if minutes == 0:
        game_on(False)
        log(" Игровое время закончилось, закрываю аккаунт")
    elif time_snap is None:
        time_snap = datetime.now
().time()
        log(" Был вход в игровой аккаунт")
    else:
        now = datetime.now
().time()
        r = now.minute + now.hour * 60 - time_snap.minute - time_snap.hour * 60
        minutes -= r
        time_snap = now
        log(f" Уменьшаю игровое время на {r} минут")
        
# Если не в игровой аккаунте
else:
    log("Игровой аккаунт НЕ активен")
    time_step = None
     
log(f"Игровые минуты: {minutes}, время фиксации: {time_snap}")
# Активация игрового аккаунта
game_on(minutes > 0)
log("Игровой аккаунт активирован" if minutes > 0 else "Игровой аккаунт отключен")
    
# Сохранение данных
with open(FILE, "w", encoding="utf-8") as f:
    t = None if time_step is None else int(time_step.minute + time_step.hour * 60)
    json.dump({"time_snap": t,
               "minutes": minutes,
               "last_add_date":datetime.now().date().isoformat()}, f, indent=4)
    log("Записываю изменения в файл")