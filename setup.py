from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'serial_motor'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
    ],
    install_requires=[
        'setuptools',
        'serial_motor_msgs',  # <-- Add this to enable importing the message package
    ],
    zip_safe=True,
    maintainer='fastbot',
    maintainer_email='fastbot@todo.todo',
    description='ROS2 motor driver using serial communication',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'motor_driver = serial_motor.motor_driver:main',
        ],
    },
)