#!/usr/bin/env bash
set -e

MOUNT_PATH="$1"

if mountpoint -q "$MOUNT_PATH"; then
  fusermount -uz "$MOUNT_PATH"
fi
