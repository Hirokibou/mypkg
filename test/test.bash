#!/bin/bash
set -euo pipefail

dir=~
[ "$1" != "" ] && dir="$1"   # 引数があったらそこを ros2_ws のある場所にする
cd "$dir/ros2_ws"

set +u
source /opt/ros/jazzy/setup.bash
set -u

colcon build --symlink-install

set +u
source "$dir/ros2_ws/install/setup.bash"
set -u

echo "AMENT_PREFIX_PATH=$AMENT_PREFIX_PATH"
ros2 pkg prefix mypkg

timeout 10 ros2 launch mypkg talk_listen.launch.py > /tmp/mypkg.log 2>&1 || true
cat /tmp/mypkg.log           # ログを表示（失敗時の原因調査用）
grep -q 'Listen: 10' /tmp/mypkg.log
