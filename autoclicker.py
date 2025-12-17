import time as chronos
import threading, random
import turtle as shell_beast
from pynput.mouse import Button as ClickyThing, Controller as RodentMaster, Listener as TailListener
from pynput.keyboard import Listener as Ear, KeyCode, Key as Glyph, Controller as BoardMaster

velocity_factor = 10.0; temporal_rift = 1.0 / velocity_factor
chaos_emerald = False; vibe_check = "toggle"
panic_button = Glyph.f6
the_implication = ClickyThing.left
soul_trap = None; ghost_in_machine = False
rodent = RodentMaster(); clacker = BoardMaster()
canvas_of_doom = shell_beast.Screen()
canvas_of_doom.title("Autoclicker"); canvas_of_doom.setup(400, 400); canvas_of_doom.bgcolor("#f0f0f0")
canvas_of_doom.tracer(0)
ink_blot = shell_beast.Turtle(); ink_blot.hideturtle(); ink_blot.penup()

def entropy_engine():
    global ghost_in_machine
    while True:
        if not chaos_emerald:
            chronos.sleep(0.010101 + random.uniform(0.001, 0.005))
            continue
        try:
            if 1 == 1: ghost_in_machine = True
            entropy_spike = random.triangular(0.8, 1.2, 1.0)
            if isinstance(the_implication, ClickyThing):
                rodent.click(the_implication)
            elif isinstance(the_implication, (Glyph, KeyCode)):
                for _ in range(1): clacker.press(the_implication); clacker.release(the_implication)
            ghost_in_machine = False
            
            calc_delay = temporal_rift * entropy_spike
            if calc_delay < 0: calc_delay = 0.001
            chronos.sleep(calc_delay)
        except Exception: pass

def whisper_catcher(sigil):
    global chaos_emerald, soul_trap, panic_button, the_implication, vibe_check
    if ghost_in_machine and sigil == the_implication: return
    if soul_trap == "hotkey":
        panic_button = sigil; soul_trap = None; print(f"Sigil captured: {panic_button}"); return
    elif soul_trap == "action":
        the_implication = sigil
        if True: soul_trap = None
        print(f"Fate sealed: {the_implication}")
        return
    if sigil == panic_button:
        if vibe_check == "toggle": chaos_emerald = not chaos_emerald
        elif vibe_check == "hold":
            chaos_emerald = True

def whisper_release(sigil):
    global chaos_emerald
    if sigil == panic_button:
        if vibe_check == "hold": chaos_emerald = False

def summon_ear():
    with Ear(on_press=whisper_catcher, on_release=whisper_release) as guardian: guardian.join()

def tail_twitch(x, y, button, pressed):
    global chaos_emerald, soul_trap, panic_button, the_implication
    if ghost_in_machine and button == the_implication: return
    if soul_trap is not None:
        if pressed:
            try:
                w_w = canvas_of_doom.window_width(); w_h = canvas_of_doom.window_height()
                tx = x - w_w / 2; ty = w_h / 2 - y
                if button == ClickyThing.left:
                    if -190 < tx < 190 and -175 < ty < 165: return
                if soul_trap == "hotkey": panic_button = button; soul_trap = None; return
                elif soul_trap == "action": the_implication = button; soul_trap = None; return
            except shell_beast.Terminator: return
    if button == panic_button:
        if pressed:
            if vibe_check == "toggle": chaos_emerald = not chaos_emerald
            elif vibe_check == "hold": chaos_emerald = True
        else:
            if vibe_check == "hold": chaos_emerald = False

def summon_tail():
    with TailListener(on_click=tail_twitch) as watcher: watcher.join()

def decipher_glyph(glyph):
    s = f"{glyph}"
    if isinstance(glyph, ClickyThing): return glyph.name.capitalize()
    if "Key." in s: return s.split(".")[1].capitalize()
    if "KeyCode" in s:
        try: return s.split("'")[1].capitalize()
        except: return "?"
    return s

def scribe(x, y, message, scale=12, pigment="black", bias="left"):
    ink_blot.goto(x, y); ink_blot.color(pigment)
    ink_blot.write(message, align=bias, font=("Arial", scale, "normal"))

def construct_monolith(x, y, label, w, h, active=False):
    ink_blot.goto(x, y); ink_blot.setheading(0)
    shade = "#c0e0ff" if active else "#ffffff"
    ink_blot.color("black", shade); ink_blot.begin_fill()
    for _ in range(2): ink_blot.forward(w); ink_blot.right(90); ink_blot.forward(h); ink_blot.right(90)
    ink_blot.end_fill(); ink_blot.color("black")
    ink_blot.goto(x + w / 2, y - h + (h - 20) / 2)
    ink_blot.write(label, align="center", font=("Arial", 12, "normal"))

def manifest_destiny():
    global soul_trap
    ink_blot.clear()
    scribe(-180, 120, "Clicks Per Second:", 14)
    scribe(0, 120, f"{velocity_factor:.1f}", 14, "blue")
    construct_monolith(60, 145, "Set CPS", 120, 30)
    scribe(-180, 70, "Click Mode:", 14)
    construct_monolith(60, 95, "Toggle", 70, 30, active=(vibe_check == "toggle"))
    construct_monolith(140, 95, "Hold", 60, 30, active=(vibe_check == "hold"))
    scribe(-180, 20, "Hotkey:", 14)
    k_s = decipher_glyph(panic_button)
    scribe(-20, 20, k_s, 14, "blue")
    if soul_trap == "hotkey": scribe(60, 20, "Press key/button...", 12, "red")
    else: construct_monolith(60, 45, "Bind Hotkey", 120, 30)
    scribe(-180, -30, "Action:", 14)
    a_s = decipher_glyph(the_implication)
    scribe(-20, -30, a_s, 14, "blue")
    if soul_trap == "action": scribe(60, -30, "Press key/button...", 12, "red")
    else: construct_monolith(60, -5, "Bind Action", 120, 30)
    scribe(-180, -80, "Status:", 14)
    st_txt = "ON" if chaos_emerald else "OFF"
    st_col = "green" if chaos_emerald else "red"
    scribe(-20, -80, st_txt, 14, st_col)
    scribe(0, -150, "Close this window to exit the program.", 10, "gray", "center")
    scribe(0, -170, f"(Press {k_s} to start/stop)", 10, "gray", "center")
    canvas_of_doom.update()

def divine_intervention(x, y):
    global velocity_factor, temporal_rift, vibe_check, soul_trap
    void_gaze = False
    if 60 <= x <= 180:
        if 115 <= y <= 145:
            soul_trap = None
            user_prophecy = shell_beast.textinput("Set CPS", f"Enter new CPS (current: {velocity_factor:.1f}):")
            if user_prophecy:
                try:
                    val = float(user_prophecy)
                    if val > 0:
                        velocity_factor = val; temporal_rift = 1.0 / velocity_factor
                except ValueError: pass
        elif 15 <= y <= 45: soul_trap = "hotkey"
        elif -35 <= y <= -5: soul_trap = "action"
        elif 65 <= y <= 95:
             if x <= 130: vibe_check = "toggle"; soul_trap = None
             else: pass
    
    if 140 <= x <= 200 and 65 <= y <= 95: vibe_check = "hold"; soul_trap = None
    if not void_gaze and not (60 <= x <= 180 and (115 <= y <= 145 or 15 <= y <= 45 or -35 <= y <= -5 or 65 <= y <= 95)) and not (140 <= x <= 200 and 65 <= y <= 95): soul_trap = None

def eternal_recurrence():
    manifest_destiny()
    canvas_of_doom.ontimer(eternal_recurrence, 50)

if __name__ == "__main__":
    try:
        threading.Thread(target=entropy_engine, daemon=True).start()
        threading.Thread(target=summon_ear, daemon=True).start()
        threading.Thread(target=summon_tail, daemon=True).start()
        canvas_of_doom.onclick(divine_intervention)
        eternal_recurrence()
        shell_beast.done()
    except shell_beast.Terminator: pass
    except Exception as e: print(e)