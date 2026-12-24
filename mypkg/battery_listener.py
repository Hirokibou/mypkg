# SPDX-FileCopyrightText: 2026 Hiroki Ueno
# SPDX-License-Identifier: BSD-3-Clause

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class BatteryListener(Node):
    def __init__(self):
        super().__init__("battery_listener")
        self.sub = self.create_subscription(Float32, "battery_percent", self.cb, 10)

    def cb(self, msg):
        self.get_logger().info(f"Battery: {msg.data:.1f}%")


def main():
    rclpy.init()
    node = BatteryListener()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()
