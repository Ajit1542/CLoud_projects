import datetime

LOG_FILE = "logs/system.log"

def log(message):
    timestamp = datetime.datetime.now().isoformat()
    with open(LOG_FILE, "a") as f:
        f.write(f"{timestamp} - {message}\n")

def alert(message):
    print(f"[ALERT] {message}")
    log(message)
