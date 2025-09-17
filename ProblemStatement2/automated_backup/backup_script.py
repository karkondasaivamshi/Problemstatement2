#!/usr/bin/env python3
import os
import shutil
from datetime import datetime

# --- Configuration ---
SOURCE_DIR = "/path/to/source_directory"       # Change this
BACKUP_DIR = "/path/to/backup_directory"       # Change this
LOG_FILE = "backup_log.txt"
# ---------------------

def log_message(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    full_message = f"[{timestamp}] {message}"
    print(full_message)
    with open(LOG_FILE, 'a') as log:
        log.write(full_message + "\n")

def perform_backup():
    try:
        if not os.path.exists(SOURCE_DIR):
            log_message("Source directory does not exist.")
            return
        if not os.path.exists(BACKUP_DIR):
            os.makedirs(BACKUP_DIR)

        backup_name = f"backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        destination = os.path.join(BACKUP_DIR, backup_name)
        shutil.copytree(SOURCE_DIR, destination)
        log_message(f"Backup successful. Data copied to {destination}")
    except Exception as e:
        log_message(f"Backup failed: {str(e)}")

if __name__ == "__main__":
    perform_backup()
