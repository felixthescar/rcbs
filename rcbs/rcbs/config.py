import json
import os

def load_json(path):
    with open(path) as f:
        return json.load(f)

def load_all(base_dir):
    data = os.path.join(base_dir, "data")
    return {
        "buckets": load_json(os.path.join(data, "buckets-config.json")),
        "rcbs": load_json(os.path.join(data, "rcbs-config.json")),
        "rclone": load_json(os.path.join(data, "rclone-config.json")),
        "rclone_conf": os.path.join(data, "rclone.conf")
    }

def rclone_flags(rclone_cfg):
    flags = []
    mount_flags = rclone_cfg.get("mount_flags", {})

    for key, value in mount_flags.items():
        cli_key = "--" + key.replace("_", "-")

        if isinstance(value, bool):
            if value:
                flags.append(cli_key)
        else:
            flags.append("{} {}".format(cli_key, value))

    return " ".join(flags)
