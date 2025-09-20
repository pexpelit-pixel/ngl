import requests
import uuid
import threading
import time
import random
import json
import os

# ========== KONFIGURASI ==========
USERNAMES = ["ehcaaa2", "gen72958"]
THREADS = 5
LOOP = True  # Loop terus-menerus
# =================================

ngl_url = "https://ngl.link/api/submit"
headers = {
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "Accept": "*/*",
    "X-Requested-With": "XMLHttpRequest"
}

proxy_list = [
    "45.38.107.97:6014:ivrldxkk:82x5uamy8zog",
    "207.244.217.165:6712:ivrldxkk:82x5uamy8zog",
    "104.222.161.211:6343:ivrldxkk:82x5uamy8zog",
    "64.137.96.74:6641:ivrldxkk:82x5uamy8zog",
    "216.10.27.159:6837:ivrldxkk:82x5uamy8zog",
    "136.0.207.84:6661:ivrldxkk:82x5uamy8zog",
    "142.147.128.93:6593:ivrldxkk:82x5uamy8zog"
]

# WARNA
GREEN  = "\033[92m"
RED    = "\033[91m"
YELLOW = "\033[93m"
BLUE   = "\033[94m"
RESET  = "\033[0m"

# 🔹 Load history (opsional, supaya pesan tidak duplikat)
HISTORY_FILE = "sent_history.json"
if os.path.exists(HISTORY_FILE):
    with open(HISTORY_FILE, "r", encoding="utf-8") as f:
        history_data = f.read()
    sent_history = json.loads(history_data) if history_data else {}
else:
    sent_history = {}

# 🔹 Proxy random
def get_random_proxy():
    ip, port, user, pwd = random.choice(proxy_list).split(":")
    proxy_url = f"http://{user}:{pwd}@{ip}:{port}"
    return {"http": proxy_url, "https": proxy_url}

# 🔹 Save history
def save_history():
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(sent_history, f, indent=2)

# 🔹 Ambil pesan dari AI Pollinations
def fetch_ai_message():
    phrases = [
        "puji aku dengan sebutan sayang banget full emoji DON'T ADD EXTRA TEXT",
        "ucapin cute kawai kaomoji Selamat pagi cantik DON'T ADD EXTRA TEXT",
        "ucapin Kamu luar biasa DON'T ADD EXTRA TEXT",
        "ucapin Semangat terus DON'T ADD EXTRA TEXT",
        "ucapin Kamu pintar dan hebat DON'T ADD EXTRA TEXT",
        "ucapin Hari ini penuh berkah DON'T ADD EXTRA TEXT",
        "ucapin Tetap ceria ya DON'T ADD EXTRA TEXT",
        "ucapin Kamu spesial banget DON'T ADD EXTRA TEXT"
    ]
    emojis = ["💞", "🌹", "😊", "😖", "💖", "✨", "💐"]
    prompt = random.choice(phrases) + " " + random.choice(emojis) + "sayang"
    url = f"https://text.pollinations.ai/{prompt.replace(' ', '%20')}"
    try:
        r = requests.get(url, timeout=10)
        text = r.text.strip() if r.status_code == 200 else prompt
    except:
        text = prompt
    text += " " + random.choice(emojis)
    return text

# 🔹 Kirim pesan ke NGL
def send_message(username, message):
    device_id = str(uuid.uuid4())
    data = {
        "username": username,
        "question": message,
        "deviceId": device_id,
        "gameSlug": "",
        "referrer": ""
    }
    proxy = get_random_proxy()
    try:
        r = requests.post(ngl_url, data=data, headers=headers, proxies=proxy, timeout=15)
        if r.status_code == 200:
            print(f"{GREEN}[OK]{RESET} {username} ← \"{message}\"")
            sent_history.setdefault(username, []).append(message)
            save_history()
        else:
            print(f"{RED}[FAIL]{RESET} {username} ← \"{message}\" → {r.status_code}")
    except Exception as e:
        print(f"{RED}[ERR]{RESET} {username} ← \"{message}\" → {e}")

# 🔹 Worker thread
def worker(username):
    while True:
        msg = fetch_ai_message()
        if msg not in sent_history.get(username, []):
            send_message(username, msg)
        time.sleep(random.uniform(0.5, 2.0))

# 🔹 Main loop
def main():
    print(f"{BLUE}=== NGL AUTO-SENDER w/ SMART AI MESSAGES (No mess.txt) ==={RESET}")
    threads = []
    for username in USERNAMES:
        for _ in range(THREADS):
            t = threading.Thread(target=worker, args=(username,))
            t.daemon = True
            threads.append(t)
            t.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print(f"{YELLOW}\nStopped by user{RESET}")

if __name__ == "__main__":
    main()
