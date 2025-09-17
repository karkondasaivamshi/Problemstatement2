#!/usr/bin/env python3
import psutil
import json
from datetime import datetime

# Load thresholds
with open('thresholds.json', 'r') as f:
    thresholds = json.load(f)

# Log file
log_file = 'health_log.txt'

def log_alert(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    full_message = f"[{timestamp}] {message}"
    print(full_message)
    with open(log_file, 'a') as f:
        f.write(full_message + "\n")

def check_cpu():
    cpu = psutil.cpu_percent(interval=1)
    if cpu > thresholds['cpu']:
        log_alert(f"High CPU usage detected: {cpu}% (Threshold {thresholds['cpu']}%)")
    else:
        print(f"CPU usage: {cpu}%")

def check_memory():
    mem = psutil.virtual_memory().percent
    if mem > thresholds['memory']:
        log_alert(f"High Memory usage detected: {mem}% (Threshold {thresholds['memory']}%)")
    else:
        print(f"Memory usage: {mem}%")

def check_disk():
    disk = psutil.disk_usage('/').percent
    if disk > thresholds['disk']:
        log_alert(f"High Disk usage detected: {disk}% (Threshold {thresholds['disk']}%)")
    else:
        print(f"Disk usage: {disk}%")

if __name__ == "__main__":
    print("=== System Health Check ===")
    check_cpu()
    check_memory()
    check_disk()
    print("===========================")
