#!/usr/bin/env bash

mkdir -p ~/.config/systemd/user
cp rcbs@.service ~/.config/systemd/user/

systemctl --user daemon-reexec
systemctl --user daemon-reload
