kk# SPDX-FileCopyrightText: 2026 Hiroki Ueno
# SPDX-License-Identifier: BSD-3-Clause

import rclpy
from rclpy.node import Node
from std_msgs.msg import Int16

class Listener(Node):
	def __init__(self):
		super().__init__("listener") #Nodeのオブジェクトとしての初期化
		self.sub = self.create_subscription(Int16, "countup", self.cb, 10)

	def cb(self, msg):                                           #メッセージが届くたびに呼ばれる
    		self.get_logger().info("Listen: %d" % msg.data)    #msgの中身をログとして表示


def main():
    rclpy.init()
    node = Listener()
    rclpy.spin(node)
