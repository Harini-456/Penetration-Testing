from datetime import datetime

def log_activity(msg):
    with open("logs.txt", "a") as f:
        f.write(f"{datetime.now()} - {msg}\n")
