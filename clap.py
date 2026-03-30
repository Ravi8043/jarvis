import sounddevice as sd
import numpy as np
import subprocess
import time

THRESHOLD = 0.8       # increase sensitivity (reduce noise)
CLAP_GAP = 0.5
COOLDOWN = 2          # prevent multiple triggers

last_clap_time = 0
clap_count = 0
last_trigger_time = 0

def open_chatgpt():
    print("Opening ChatGPT...")
    subprocess.Popen(["start", "https://chat.openai.com/"], shell=True)

def detect_clap(indata, frames, time_info, status):
    global last_clap_time, clap_count, last_trigger_time
    
    volume = np.linalg.norm(indata)
    
    if volume > THRESHOLD:
        now = time.time()

        # Ignore rapid duplicate spikes (debounce)
        if now - last_clap_time < 0.2:
            return
        
        if now - last_clap_time < CLAP_GAP:
            clap_count += 1
        else:
            clap_count = 1
        
        last_clap_time = now

        print(f"Clap {clap_count}")

        if clap_count == 2:
            # Cooldown to prevent spam
            if now - last_trigger_time > COOLDOWN:
                open_chatgpt()
                last_trigger_time = now
            
            clap_count = 0

with sd.InputStream(callback=detect_clap):
    print("Listening for claps...")
    while True:
        time.sleep(0.1)

    