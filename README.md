install 


sudo apt update
sudo apt install python3-pip -y
pip install requests plyer

# Server Monitor – Python HTTP Health Checker 🔔

A lightweight Python script that continuously monitors a web server endpoint and alerts you if it becomes unavailable or returns a non-200 response.

This project was created to monitor a personal server endpoint:

```
https://data.sunita.space/
```

The monitor checks the server every **10 seconds**, logs the results, and triggers a **sound alert** if the server fails.

---

# Features

* Checks server status every **10 seconds**
* Detects **HTTP status errors**
* Detects **network failures**
* Plays a **sound alert** when the server is down
* Writes logs with timestamps
* Simple to run on **Ubuntu / Linux**
* Works inside a **Python virtual environment**

---

# Project Structure

```
server_monito/
│
├── server_monitor.py
├── README.md
└── server_monitor.log
```

---

# Requirements

System:

* Linux / Ubuntu
* Python 3.9+
* Internet connection

Python libraries:

```
requests
```

Sound player:

```
pulseaudio-utils
```

---

# Installation

## 1. Clone or Create Project Folder

```
mkdir server_monito
cd server_monito
```

---

## 2. Create Virtual Environment

```
python3 -m venv venv
```

Activate:

```
source venv/bin/activate
```

---

## 3. Install Python Dependencies

```
pip install requests
```

---

## 4. Install Sound Player (Ubuntu)

```
sudo apt install pulseaudio-utils
```

This allows the script to play an **alarm sound** when the server fails.

---

# Server Monitor Script

Create file:

```
server_monitor.py
```

Paste the following code:

```python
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
```

---

# Running the Monitor

Activate environment:

```
source venv/bin/activate
```

Run the monitor:

```
python server_monitor.py
```

---

# Example Output

Normal operation:

```
[2026-03-04 21:40:00] Monitoring started
[2026-03-04 21:40:10] Server OK - 200
[2026-03-04 21:40:20] Server OK - 200
```

Server failure:

```
[2026-03-04 21:42:15] ALERT: Server returned 500
```

When this happens:

* An **alarm sound plays**
* The alert is written to the **log file**

---

# Log File

Logs are written to:

```
/home/rachappa/server_monitor.log
```

Example:

```
[2026-03-04 21:42:15] ALERT: Server returned 500
```

View logs live:

```
tail -f ~/server_monitor.log
```

---

# Testing Alerts

To test the alert system, temporarily change the URL in the script:

```
URL = "https://data.sunita.space/test123"
```

This will cause a **404 or error response**, triggering the alert.

---

# Stopping the Monitor

Press:

```
CTRL + C
```

---

# Possible Improvements

Future enhancements could include:

* Telegram alert notifications
* Email alerts
* Multiple server monitoring
* Alert only after **3 consecutive failures**
* Downtime duration tracking
* Systemd service for automatic startup
* Cloud monitoring dashboard

---

# Use Case

This script is useful for:

* Personal server monitoring
* Home lab monitoring
* API health checks
* Small backend uptime verification

It provides a **simple lightweight alternative** to large monitoring systems.

---

# License

Open-source – free to use and modify.
