# RCBS – Rclone Bucket Solution

RCBS is a lightweight Python + Bash system to declaratively mount and monitor
rclone-backed S3 buckets as user services.

## Features

- Config-driven bucket mounts
- Healthchecks & auto-remount
- systemd user service support
- Cron-compatible
- No root required (where possible)
- Python 3.6+

## Project Layout

bin/ # shell wrappers
data/ # configuration
rcbs/ # python logic
deployment/ # systemd units
rcbs.py # entrypoint


## Quick Start

```bash
git clone https://github.com/you/rcbs.git
cd rcbs

cp data/*.example data/
vim data/buckets-config.json
vim data/rcbs-config.json
vim data/rclone.conf

python3 rcbs.py
```
