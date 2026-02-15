import tkinter as tk
from tkinter import PhotoImage
import threading
import main
import time
import datetime
import sys, os
import sys, os

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS  # PyInstaller temp folder
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

running = False

root = tk.Tk()

root.title("Duggu Voice Assistant")
root.geometry("544x650")
root.config(bg="#0a0a0a")
icon_img = tk.PhotoImage(file=resource_path("mic.png"))
root.iconphoto(True, icon_img)
# root.overrideredirect(True)
# root.attributes("-topmost", True)
# root.geometry("120x120+100+100")
# root.config(bg="black")
# root.wm_attributes("-transparentcolor", "black")

# def start_move(event):
#     root.x = event.x
#     root.y = event.y

# def do_move(event):
#     deltax = event.x - root.x
#     deltay = event.y - root.y
#     x = root.winfo_x() + deltax
#     y = root.winfo_y() + deltay
#     root.geometry(f"+{x}+{y}")

# root.bind("<Button-1>", start_move)
# root.bind("<B1-Motion>", do_move)

# from PIL import Image, ImageTk
# import sys, os

# def resource_path(relative_path):
#     try:
#         base_path = sys._MEIPASS
#     except Exception:
#         base_path = os.path.abspath(".")
#     return os.path.join(base_path, relative_path)

# img = Image.open(resource_path("mic.png")).resize((100,100))
# photo = ImageTk.PhotoImage(img)

# label = tk.Label(root, image=photo, bg="black")
# label.pack()

# label.config(bg="#1f1f1f")  # glow dark

# label.config(bg="black")

# BACKGROUND IMAGE

from PIL import Image, ImageTk
import sys, os

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


bg_label = tk.Label(root)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

# img_path = os.path.join(os.path.dirname(__file__), "bg.png")
# original_bg = Image.open(img_path)
img_path = resource_path("bg.png")
original_bg = Image.open(img_path)

def resize_bg(event=None):
    w = root.winfo_width()
    h = root.winfo_height()

    if w < 50 or h < 50:
        return

    resized = original_bg.resize((w, h), Image.LANCZOS)
    bg_img = ImageTk.PhotoImage(resized)

    bg_label.config(image=bg_img)
    bg_label.image = bg_img

root.bind("<Configure>", resize_bg)
root.after(200, resize_bg)

bg_label.lower()   # sabse important
# TITLE

title = tk.Label(root , text="Duggu Voice Assistsnt", font=("Arial" , 24,"bold"), bg="#0a0a0a" , fg="#00ffee")
title.pack(pady=15)

# STATUS

status = tk.Label(root , text="Status: Idle", font=("Arial" ,12), bg="#0a0a0a" , fg="yellow")
status.pack()

# HEARD TEXT 
heard_text = tk.StringVar()
heard_label = tk.Label(root, textvariable=heard_text,
                       font=("Arial", 11),
                       wraplength=400,
                       bg="#0a0a0a", fg="white")
heard_label.pack(pady=10)

# ANIMATED MIC 
mic_label = tk.Label(root, text="🎤", font=("Arial", 50),
                     bg="#0a0a0a", fg="gray")
mic_label.pack(pady=10)

def animate_mic():
    while running:
        mic_label.config(fg="#00ffcc")
        time.sleep(0.4)
        mic_label.config(fg="gray")
        time.sleep(0.4)

# DUGGU THREAD

def run_duggu():
    global running
    running = True
    status.config(text="Status: Listening..." , fg="#00ffcc")
    
    threading.Thread(target=animate_mic , daemon=True).start()
    
    while running:
        text = main.listen()
        heard_text.set("Heard: " + text)

        if any(w in text for w in main.WAKE_WORDS):
            main.speak("Yes, I'm listening.")
            command = main.listen()
            heard_text.set("Command: " + command)
            main.processCommand(command)

    status.config(text="Status: Stopped", fg="red")
    
 #BUTTON STYLE 
def round_button(txt, cmd):
    return tk.Button(root, text=txt,
                     command=cmd,
                     font=("Arial", 12, "bold"),
                     bg="#00ffee", fg="black",
                     relief="flat", padx=20, pady=10)

# BUTTONS
start_btn = round_button("Start Duggu", lambda: threading.Thread(target=run_duggu, daemon=True).start())
start_btn.pack(pady=10)

def stop():
    global running
    running = False

stop_btn = round_button("Stop Duggu", stop)
stop_btn.pack(pady=5)

#AUTO START 
# root.after(1000, lambda: threading.Thread(target=run_duggu, daemon=True).start())

# CLOCK
clock_label = tk.Label(root, font=("Arial", 12),
                       bg="#0f0f0f", fg="white")
clock_label.pack()

def update_time():
    now = datetime.datetime.now().strftime("%I:%M:%S %p")
    clock_label.config(text=now)
    root.after(1000, update_time)

update_time()

root.mainloop()
    