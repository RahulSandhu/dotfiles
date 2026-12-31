#!/bin/bash

NOTSE_BIN="$HOME/.local/share/go/bin/notse"

# Select the visible window if there are several, otherwise a hidden one
read -r ID STATE VISIBLE <<< "$(swaymsg -t get_tree | jq -r '
    [.. | objects | select(.app_id? == "notse")] |
    (map(select(.visible))[0] // .[0]) |
    "\(.id) \(.scratchpad_state) \(.visible)"
' 2>/dev/null)"

if [ -z "$ID" ] || [ "$ID" = "null" ]; then
    kitty --class notse -e "$NOTSE_BIN" &
elif [ "$VISIBLE" = "true" ]; then
    swaymsg "[con_id=$ID] move scratchpad" > /dev/null
elif [ "$STATE" != "none" ]; then
    swaymsg "[con_id=$ID] scratchpad show" > /dev/null
else
    swaymsg "[con_id=$ID] move to workspace current, focus" > /dev/null
fi
