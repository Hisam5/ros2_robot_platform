from setuptools import setup

package_name = 'six_wheel_car'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/description', ['description/six_wheel_car.urdf.xacro']),
        ('share/' + package_name + '/config', ['config/six_wheel_car_controllers.yaml']),
        ('share/' + package_name + '/launch', ['launch/six_wheel_car.launch.py']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Your Name',
    maintainer_email='you@example.com',
    description='Six wheel skid-steer robot simulation',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
        ],
    },
)
