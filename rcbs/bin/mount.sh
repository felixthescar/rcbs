#!/usr/bin/env bash
set -e

PROFILE="$1"
BUCKET="$2"
MOUNT_PATH="$3"
RCLONE_CONF="$4"
USER_NAME="$5"
RCLONE_FLAGS="$6"

if ! command -v rclone >/dev/null 2>&1; then
  echo "ERROR: rclone not installed"
  exit 1
fi

if ! command -v fusermount >/dev/null 2>&1; then
  echo "ERROR: fusermount not installed"
  exit 1
fi

if [ ! -d "$MOUNT_PATH" ]; then
  mkdir -p "$MOUNT_PATH"
  if [ -n "$USER_NAME" ]; then
    chown "$USER_NAME":"$USER_NAME" "$MOUNT_PATH" || true
  fi
fi

if mountpoint -q "$MOUNT_PATH"; then
  echo "INFO: $MOUNT_PATH already mounted"
  exit 0
fi

rclone mount \
  --config "$RCLONE_CONF" \
  "$PROFILE:$BUCKET" \
  "$MOUNT_PATH" \
  --daemon \
  $RCLONE_FLAGS
