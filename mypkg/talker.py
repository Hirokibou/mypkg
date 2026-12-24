<<<<<<< HEAD
import rclpy
from rclpy.node import Node
from person_msgs.srv import Query   #変更: 作ったQuery型を使う

rclpy.init()
node = Node("talker")


def cb(request, response):          #変更: 依頼が来るたびに呼ばれる
    if request.name == "上野嘉生":   #変更: 依頼（request）のnameを見る
        response.age = 41           #変更: 返事（response）のageに年齢を入れる
    else:
        response.age = 255          #変更: 知らない人なら255
    return response                 #変更: 返事を返す
=======
# SPDX-FileCopyrightText: 2026 Hiroki Ueno
# SPDX-License-Identifier: BSD-3-Clause

import rclpy                     #ROS 2のクライアントのためのライブラリ
from rclpy.node import Node      #ノードを実装するためのNodeクラス（クラスは第10回で）
from std_msgs.msg import Int16   #通信の型（16ビットの符号付き整数）

#変更: ここにあったrclpy.init()、node = ...、pub = ...、n = 0の4行は消す

class Talker(Node):                #変更: Nodeクラスを継承したクラスを作成
    def __init__(self):            #オブジェクトができたときに呼ばれる
        super().__init__("talker") #Nodeのオブジェクトとしての初期化
        self.pub = self.create_publisher(Int16, "countup", 10)
        self.create_timer(0.5, self.cb)
        self.n = 0
>>>>>>> lesson10

    def cb(self):             #変更: コールバックをメソッドに（classの中に書く）
        msg = Int16()
        msg.data = self.n     #変更: 属性には必ずselfをつける
        self.pub.publish(msg) #変更
        self.n += 1           #変更: global nは不要

def main():
<<<<<<< HEAD
    srv = node.create_service(Query, "query", cb)   #変更: サービスを作成（型、名前、関数）
    rclpy.spin(node)

=======
    rclpy.init()              #変更: ここで初期化
    node = Talker()           #変更: Talkerのオブジェクトを作成
    rclpy.spin(node)          #あとは__init__が呼ばれてすべてが動き出す
>>>>>>> lesson10
