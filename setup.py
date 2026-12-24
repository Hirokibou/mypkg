# SPDX-FileCopyrightText: 2026 Hiroki Ueno
# SPDX-License-Identifier: BSD-3-Clause

from setuptools import find_packages, setup
import os                  #追加。OSの機能のパッケージ
from glob import glob      #追加。グロブ（ワイルドカード）を扱う関数

package_name = 'mypkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
	(os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),  #追加
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Hiroki Ueno',
    maintainer_email='kirohi.noeu@gmail.com',
    description='a pakege for practice',
    license='BSD-3-Clause',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
  		'talker = mypkg.talker:main',      #talker.pyのmain関数をtalkerという名前で
            	'listener = mypkg.listener:main', #後で使うので書いておいてコメントアウト
		'batterytalker = mypkg.battery_talker:main',
		'batterylistener = mypkg.battery_listener:main',
        ],
    },
)
