import datetime
import os
import sys
import time

def restart_if_needed(target_hour):
    while True:
        now = datetime.datetime.now()
        if now.hour == target_hour:
            os.execv(sys.executable, [sys.executable] + sys.argv)
        time.sleep(3600)
