# mypkg
![test](https://github.com/Hirokibou/mypkg/actions/workflows/test.yml/badge.svg)
- これは、ROS2で使えるmypkgです。mypkgの内容は、以下の通りです。

## mypkg内容

### 新規追加：バッテリー残量チェック

- battery_talker(新規追加:パブリッシャー)

  ロカールPCのバッテリー残量を取得とそれをトピック(/battery_percent)を送信。

- /battery_percent(新規追加:トピック)

  パブリッシャーとサブスクライバの通信

- battery_listener(新規追加:サブスクライバ)

  トピック(/battery_percent)からメッセージを受信し、バッテリー残量を出力する。

- batterytalk_batterylisten.launch

  launchファイルで一度にパブリッシャーとサブスクライバを起動できる。

### 既存：カウント

- talker(既存:パブリッシャー)

  0.5秒おきにカウントし、それをトピック(/countup)を送信

- /countup(既存:トピック)

  パブリッシャーとサブスクライバの通信

- listener(既存:サブスクライバ)

  トピック(/countup)からメッセージを受信し、カウントを出力する。

- talk_listen.launch

  launchファイルで一度にパブリッシャーとサブスクライバを起動できる。

### その他

- package.xml

  ノードを動かすための必要なものを記述

- setup.py

  上記の実行するものを記述

## mypkgの導入方法
- リポジトリの画面で緑の"Code"を押し，"SSH"を選んでURLをコピー
- srcディデクトリで次の操作
```bash
$ cd ~/ros2_ws/src/
$ git clone git@github.com:<ユーザー名>/mypkg.git   #さっきコピーしたURL
Cloning into 'mypkg'...
（略）
Receiving objects: 100% (3/3), done.
```
導入はこれで完了

## 実行例
- 例：`batterytalk_batterylisten.launch`を起動

```bash
$ cd ~/ros2_ws        #必ず~/ros2_wsで行うこと
$ colcon build
$ source ~/.bashrc
$ ros2 launch mypkg batterytalk_batterylisten.launch.launch.py
[INFO] [launch]: All log files can be found below /home/hirokibo/.ros/log/2026-12-24-22-17-02-196189-LAPTOP-C1GR76VF-3862
[INFO] [launch]: Default logging verbosity is set to INFO
[INFO] [batterytalker-1]: process started with pid [3865]
[INFO] [batterylistener-2]: process started with pid [3866]
[batterylistener-2] [INFO] [1798118223.630272534] [battery_listener]: Battery: 73.1%
[batterylistener-2] [INFO] [1798118224.605706647] [battery_listener]: Battery: 73.1%
[batterylistener-2] [INFO] [1798118225.601074157] [battery_listener]: Battery: 73.1%
```

## 必要なソフトウェア
- ROS2
- Python

## テスト環境
- Ubuntu 24.04 LTS

## 免責事項
あくまで授業で出された課題です。mypkgの利用は自己責任でお願いします。

## 著作権とLICENSE
- このソフトウェアパッケージは、3条項BSDライセンスの下、再頒布および使用が許可されます。
- © 2026 Hiroki Ueno
