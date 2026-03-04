import requests
import time
import os
from datetime import datetime

URL = "https://data.sunita.space/"
CHECK_INTERVAL = 10
ALERT_SOUND = "/usr/share/sounds/freedesktop/stereo/alarm-clock-elapsed.oga"
LOG_FILE = "/home/rachappa/server_monitor.log"


def log(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] {message}"
    print(line)

    with open(LOG_FILE, "a") as f:
        f.write(line + "\n")


def play_sound():
    os.system(f"paplay {ALERT_SOUND}")


def send_alert(message):
    log("ALERT: " + message)
    play_sound()


def check_server():
    try:
        response = requests.get(URL, timeout=5)

        if response.status_code == 200:
            log("Server OK - 200")
        else:
            send_alert(f"Server returned {response.status_code}")

    except Exception as e:
        send_alert(f"Server unreachable: {e}")


def main():
    log("Monitoring started")

    while True:
        check_server()
        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    main()