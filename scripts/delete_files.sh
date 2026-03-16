#!/bin/bash

DIR="/var/lib/docker/volumes/YOUR_MATTERMOST_VOLUME_NAME/_data"

find "$DIR" -type f \( \
-iname "*.jpg" -o -iname "*.jpeg" -o -iname "*.png" -o -iname "*.gif" -o \
-iname "*.webp" -o -iname "*.bmp" -o -iname "*.tiff" -o \
-iname "*.mp4" -o -iname "*.mkv" -o -iname "*.mov" -o \
-iname "*.avi" -o -iname "*.webm" -o -iname "*.flv" -o -iname "*.wmv" \
\) ! -iname "profile.png" ! -iname "profile_*.png" -delete

echo "All media files deleted, except profile images."
