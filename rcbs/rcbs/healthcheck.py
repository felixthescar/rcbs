import os
import time

def is_mounted(path):
    return os.path.ismount(path)

def monitor(bucket, mount_path, mount_cb, umount_cb, logger, interval):
    while True:
        if not is_mounted(mount_path):
            logger.warning("Mount lost: %s", mount_path)
            umount_cb()
            mount_cb()
        time.sleep(interval)
