# SPDX-FileCopyrightText: 2026 Hiroki Ueno
# SPDX-License-Identifier: BSD-3-Clause
import launch
import launch_ros.actions


def generate_launch_description():
    talker = launch_ros.actions.Node(
        package='mypkg',      #パッケージの名前を指定
        executable='batterytalker',  #実行するファイルの指定
        )
    listener = launch_ros.actions.Node(
        package='mypkg',
        executable='batterylistener',
        output='screen'       #ログを端末に出すための設定
        )
    return launch.LaunchDescription([talker, listener])
