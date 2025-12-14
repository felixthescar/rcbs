#!/usr/bin/env python3

import os
import threading
from rcbs.config import load_all, rclone_flags
from rcbs.executor import run
from rcbs.logger import setup_logger
from rcbs.healthcheck import monitor
from rcbs.scheduler import restart_if_needed

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def main():
    cfg = load_all(BASE_DIR)
    rcbs_cfg = cfg["rcbs"]
    env = rcbs_cfg["env"]

    logger = setup_logger(rcbs_cfg["paths"]["log_dir"])

    bin_dir = rcbs_cfg["paths"]["bin_dir"]
    mount_sh = os.path.join(bin_dir, rcbs_cfg["wrappers"]["mount"])
    umount_sh = os.path.join(bin_dir, rcbs_cfg["wrappers"]["umount"])

    flags = rclone_flags(cfg["rclone"])

    for name, bucket in cfg["buckets"].items():
        if not bucket["enabled"].get(env):
            continue

        mount_path = bucket["mount_path"]

        def mount_cb(b=bucket):
            run(mount_sh, [
                b["rclone_profile"],
                b["bucket"],
                b["mount_path"],
                cfg["rclone_conf"],
                os.getlogin(),
                flags
            ])

        def umount_cb(b=bucket):
            run(umount_sh, [b["mount_path"]], wait=True)

        mount_cb()

        t = threading.Thread(
            target=monitor,
            args=(
                name,
                mount_path,
                mount_cb,
                umount_cb,
                logger,
                rcbs_cfg["healthcheck"]["interval_seconds"]
            )
        )
        t.daemon = True
        t.start()

    restart_if_needed(rcbs_cfg["restart_window"]["hour"])

if __name__ == "__main__":
    main()
