import webbrowser
import pyttsx3
import time
import os
import datetime
import random
import requests
import ctypes
import pyautogui
import wikipedia
import smtplib #gmail ka server smtp = simple mail transfer prortocol python built module
import ssl # secure sockets layer 
import psutil
import ast
import operator
import math
import requests
from openai import OpenAI
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def speak(text):
    engine = pyttsx3.init()

    voices = engine.getProperty('voices')

    # female voice select
    for voice in voices:
        if "female" in voice.name.lower() or "zira" in voice.name.lower():
            engine.setProperty('voice', voice.id)
            break

    engine.setProperty('rate', 170)   # speed
    engine.setProperty('volume', 1.0) # volume

    engine.say(text)
    engine.runAndWait()
    engine.stop()

 
 

'''def speak(text):
    engine = pyttsx3.init()      # har vaar nava use karna ji.
    engine.setProperty('rate', 170)
    engine.say(text)                # for male voice 
    engine.runAndWait()
    engine.stop()'''
 

def send_email(receiver, message):
    email = "mehulmehra1817@gmail.com"
    app_password = "mhhu ohgm tpgh cikn"

    context = ssl.create_default_context()

    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
        server.login(email, app_password)
        server.sendmail(email, receiver, message)
        
def get_system_info():
    cpu = psutil.cpu_percent(interval=1)
    mem = psutil.virtual_memory()
    ram_percent = mem.percent
    ram_used_gb = (mem.total - mem.available) / (1024**3)
    disk = psutil.disk_usage(os.path.expanduser("~"))
    disk_percent = disk.percent
    uptime_seconds = time.time() - psutil.boot_time()
    uptime_hours = int(uptime_seconds // 3600)
    info = {
        "cpu_percent": cpu,
        "ram_percent": ram_percent,
        "ram_used_gb": round(ram_used_gb, 2),
        "disk_percent": disk_percent,
        "uptime_hours": uptime_hours
    }
    return info

# allowed operators and functions
_allowed_operators = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos
}

_allowed_funcs = {k: getattr(math, k) for k in
                  ["sqrt", "sin", "cos", "tan", "log", "log10", "factorial", "fabs", "ceil", "floor"]}

def safe_eval(node):
    if isinstance(node, ast.Expression):
        return safe_eval(node.body)
    if isinstance(node, ast.Num):  # < Py3.8
        return node.n
    if hasattr(ast, "Constant") and isinstance(node, ast.Constant):  # Py3.8+
        if isinstance(node.value, (int, float)):
            return node.value
        else:
            raise ValueError("Unsupported constant")
    if isinstance(node, ast.BinOp):
        op = type(node.op)
        if op in _allowed_operators:
            left = safe_eval(node.left)
            right = safe_eval(node.right)
            return _allowed_operators[op](left, right)
        raise ValueError("Operator not allowed")
    if isinstance(node, ast.UnaryOp):
        op = type(node.op)
        if op in _allowed_operators:
            operand = safe_eval(node.operand)
            return _allowed_operators[op](operand)
        raise ValueError("Unary operator not allowed")
    if isinstance(node, ast.Call):
        func = node.func.id if isinstance(node.func, ast.Name) else None
        if func in _allowed_funcs:
            args = [safe_eval(a) for a in node.args]
            return _allowed_funcs[func](*args)
        raise ValueError("Function not allowed")
    raise ValueError("Expression not allowed")

def evaluate_expression(expr):
    expr = expr.strip().replace("^", "**")
    parsed = ast.parse(expr, mode='eval')
    return safe_eval(parsed)

def ai_answer(question):
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are Duggu, a friendly desktop voice assistant."},
                {"role": "user", "content": question}
            ]
        )
        answer = response.choices[0].message["content"]
        return answer
    except Exception as e:
        print(e)
        return "Sorry, I couldn’t process that."


def processCommand(c):
    c = c.lower()
    
    if any(word in c for word in ["stop dug", "stop", "exit", "quit"]):
        speak("Okay, shutting down Duggu.")
        print("Duggu stopped.")
        os._exit(0)   # ← Pura program yahan band ho jayega
        
    if "open google" in c:
        webbrowser.open("https://google.com")
        
    if "time" in c:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {current_time}")
        return

    if "date" in c:
        today = datetime.datetime.now().strftime("%d %B %Y")
        speak(f"Today's date is {today}")
        return

    if "weather" in c:
        speak("Checking today's weather, please wait.")

        # Replace with your city lat-long (example: Delhi)
        lat = 30.55367
        lon = 76.83473

        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"

        try:
            data = requests.get(url).json()
            temp = data["current_weather"]["temperature"]
            wind = data["current_weather"]["windspeed"]
            speak(f"Current temperature is {temp} degree Celsius with wind speed {wind} kilometers per hour.")
        except:
            speak("Sorry, I could not fetch the weather.")
        return

    if "play music" in c or "play song" in c:
        music_folder = r"C:\Users\mehul\Music"   # apna folder path yaha daal
        songs = os.listdir(music_folder)
        if songs:
            song = random.choice(songs)
            os.startfile(os.path.join(music_folder, song))
            speak("Playing music.")
        else:
            speak("No music files found.")
        return

    if "shutdown" in c:
        speak("Shutting down the system.")
        os.system("shutdown /s /t 1")
        return

    if "restart" in c:
        speak("Restarting the system.")
        os.system("shutdown /r /t 1")
        return

    if "sleep" in c:
        speak("Putting your system to sleep.")
        os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
        return

    if "lock" in c or "lock screen" in c:
        speak("Locking your screen.")
        ctypes.windll.user32.LockWorkStation()
        return
    
    if "screenshot" in c or "take screenshot" in c:
        speak("Taking screenshot.")
        folder = "screenshots"

        if not os.path.exists(folder):
            os.makedirs(folder)

        filename = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S") + ".png"
        path = os.path.join(folder, filename)

        img = pyautogui.screenshot()
        img.save(path)

        speak("Screenshot saved.")
        return
    
    if "search" in c:
        query = c.replace("search", "").strip()
        speak(f"Searching for {query}")
        webbrowser.open(f"https://www.google.com/search?q={query}")
        return
    
    if c.startswith("who is"):
        try:
             topic = c.replace("who is", "").replace("what is","")
             speak(f"seraching about{topic}")
             result = wikipedia.summary(topic , sentences = 8)
             speak(result)
        except Exception:
            speak("Sorry , I couldn't find information")
        return  
    
    if "system info" in c or "system information" in c or "system status" in c:
        info = get_system_info()
        speak(f"CPU usage is {int(info['cpu_percent'])} percent. RAM usage is {int(info['ram_percent'])} percent. "
              f"Disk usage is {int(info['disk_percent'])} percent. Uptime is {info['uptime_hours']} hours.")
        return
    
        # Math solver triggers
    if c.strip().startswith("calculate") or c.strip().startswith("what is") or c.strip().startswith("solve"):
        # remove trigger word
        expr = c.lower()
        for pref in ["calculate", "what is", "solve"]:
            if expr.startswith(pref):
                expr = expr[len(pref):].strip()
                break
        if not expr:
            speak("What would you like me to calculate?")
            return
        try:
            result = evaluate_expression(expr)
            speak(f"The result is {result}")
        except Exception as e:
            print("Math eval error:", e)
            speak("Sorry, I could not calculate that.")
        return
    
    if "joke" in c:
        try:
            response = requests.get("https://v2.jokeapi.dev/joke/Any").json()

            if response["type"] == "single":
                joke = response["joke"]
            else:
                joke = response["setup"] + " ... " + response["delivery"]

            speak(joke)

        except:
            speak("Sorry, I couldn't fetch a joke right now.")

        return

    elif "open youtube" in c:
        yt_path = r"C:\Users\mehul\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Chrome Apps\YouTube.lnk"
        os.startfile(yt_path)
        speak("Opening YouTube app")
    
    elif "open instagram" in c:    
        insta_path = r"C:\Users\mehul\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Chrome Apps\Instagram.lnk"
        os.startfile(insta_path)
        speak("Opening Instagram app")
    
    elif "open vscode" in c:
        vscode_path = r"C:\Users\mehul\OneDrive\Desktop\Visual Studio Code.lnk"
        os.startfile(vscode_path)
        speak("Opening Visual Studio Code")
        
    elif "whatsapp" in c:
        wp_path = r"C:\Users\Mehul\Desktop\WhatsApp.lnk"
        os.startfile(wp_path)
        speak("Opening whatsapp")
        
    else:
        speak("Let me check.")
        reply = ai_answer(c)
        speak(reply)
        return


speak("sat shri akaal ji , How may i help you.")
time.sleep(1)

import queue
import sounddevice as sd
import json
from vosk import Model, KaldiRecognizer

WAKE_WORDS = ["duggu", "hey duggu", "hello duggu" , "hey google" , "hello"]

# model = Model("vosk-model-small-en-us-0.15")
import sys , os
from vosk import Model 

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS  # PyInstaller temp folder
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

model_path = resource_path("vosk-model-small-en-us-0.15")
print("MODEL PATH:", model_path)  # debug
model = Model(model_path)

q = queue.Queue()

def callback(indata, frames, time, status):
    q.put(bytes(indata))

samplerate = 16000
rec = KaldiRecognizer(model, samplerate)

import time  

def listen(timeout=2.4):
    rec.Reset()
    last_sound_time = time.time()
    full_text = ""
    
    with sd.RawInputStream(samplerate=16000, blocksize=4000, dtype='int16',
                           channels=1, callback=callback):
        print(" Listening...")
        while True:
            data = q.get()
            if rec.AcceptWaveform(data):
                result = json.loads(rec.Result())
                text = result.get("text", "")
                if text:
                    full_text += " " + text
                    last_sound_time = time.time()
            
            else:
                partial = json.loads(rec.PartialResult()).get("partial" , "")
                if partial:
                    last_sound_time = time.time()
                    
            if time.time() - last_sound_time > timeout:
                break
    final_text = full_text.strip().lower()
    print("Final Heard:" , final_text) 
    return final_text                           
        

#  MAIN LOOP
def start_duggu():
    speak("Duggu activated.")
    while True:
        text = listen()

        if any(w in text for w in WAKE_WORDS):
            speak("Yes, I'm listening.")
            command = listen()
            processCommand(command)
            
if __name__ == "__main__":
    start_duggu()
            
# while True:
#     text = listen()
    
#     if not text:
#         continue
    
#     print("wake heard:" , text)
    
#     if any(w in text for w in WAKE_WORDS):
#         speak("Yes, I'm listening.")
        
#         time.sleep(0.5) # for mic stability
        
#         command = listen(timeout=2)
        
#         if not command:
#             speak("I didn't hear a command")
#             continue
        
#         print("Command:" , command)
#         processCommand(command)
        
   
        
        
 