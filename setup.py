from setuptools import find_packages, setup

package_name = 'drone_core'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='duadelhath',
    maintainer_email='duadelhath22@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
         'gps = drone_core.gps:main',
            'barometer = drone_core.barometer:main',
            'lidar_altimeter = drone_core.lidar_altimeter:main',
            'compass = drone_core.compass:main',
            'esc_motors = drone_core.esc_motors:main',
            'gimbal = drone_core.gimbal:main',
            'servo_drop = drone_core.servo_drop:main',
            'battery_health = drone_core.battery_health:main',
            'flight_controller = drone_core.flight_controller:main',
            'failsafe = drone_core.failsafe:main',
        ],
    },
)
