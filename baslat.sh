#!/bin/bash
killall -9 gzserver gzclient 2>/dev/null || true
source /opt/ros/humble/setup.bash
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export GAZEBO_MODEL_PATH="$SCRIPT_DIR:$GAZEBO_MODEL_PATH"
export GAZEBO_MODEL_DATABASE_URI=""

# chassis -> lidar_link ve chassis -> imu_link sabit TF donusumleri
ros2 run tf2_ros static_transform_publisher --x 0.2055 --y 0.0 --z 0.325 --roll 0 --pitch 0 --yaw 0 --frame-id chassis --child-frame-id lidar_link &
TF_LIDAR_PID=$!
ros2 run tf2_ros static_transform_publisher --x 0.0 --y 0.0 --z 0.0 --roll 0 --pitch 0 --yaw 0 --frame-id chassis --child-frame-id imu_link &
TF_IMU_PID=$!

trap "kill $TF_LIDAR_PID $TF_IMU_PID 2>/dev/null || true" EXIT

ros2 launch gazebo_ros gazebo.launch.py world:="$SCRIPT_DIR/kutu_lidar.world"
