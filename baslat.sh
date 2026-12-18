#!/bin/bash
killall -9 gzserver gzclient 2>/dev/null || true
source /opt/ros/humble/setup.bash
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ros2 launch "$SCRIPT_DIR/launch/sim.launch.py"
