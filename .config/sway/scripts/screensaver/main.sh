#!/bin/bash

pkill swayidle
exec swayidle -w \
    timeout 600 'swaymsg workspace number 99; swaymsg "exec kitty -o confirm_os_window_close=0 --class eye-screensaver python3 ~/.config/sway/scripts/screensaver/eyes.py"' \
    resume 'swaymsg "[app_id=eye-screensaver] kill"; swaymsg workspace back_and_forth; swaymsg seat seat0 cursor move 960 600'
