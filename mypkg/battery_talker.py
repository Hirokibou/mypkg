# SPDX-FileCopyrightText: 2026 Hiroki Ueno
# SPDX-License-Identifier: BSD-3-Clause

import psutil
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class BatteryTalker(Node):
    def __init__(self):
        super().__init__("battery_talker")
        self.pub = self.create_publisher(Float32, "battery_percent", 10)
        self.create_timer(1.0, self.cb)  # バッテリー監視なので1秒周期（必要に応じて0.5などに変更）

    def cb(self):
        battery = psutil.sensors_battery()
        if battery is None:
            self.get_logger().warn("バッテリーが検出されませんでした。")
            return

        msg = Float32()
        msg.data = float(battery.percent)
        self.pub.publish(msg)


def main():
    rclpy.init()
    node = BatteryTalker()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()
