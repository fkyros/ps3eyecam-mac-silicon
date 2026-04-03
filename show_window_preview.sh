#!/bin/bash

# Get the directory where this script is located
DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# 1. Check for Virtual Environment
if [ ! -d "$DIR/.venv" ]; then
    echo "--- Initial Setup: Creating Virtual Environment ---"
    python3 -m venv "$DIR/.venv"
    echo "Installing dependencies (numpy, opencv-python, pyvirtualcam)..."
    "$DIR/.venv/bin/pip" install --upgrade pip
    "$DIR/.venv/bin/pip" install numpy opencv-python pyvirtualcam
    echo "--- Setup Complete ---"
fi

echo "--- PS3 Eye Camera Window Preview ---"
"$DIR/.venv/bin/python3" "$DIR/src/camera_preview.py"
