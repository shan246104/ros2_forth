from setuptools import setup
package_name = 'forth_study'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name,['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='iyuoso',
    maintainer_email='iyuoso@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'publisher=forth_study.publisher:main',
            'subscriber=forth_study.subscriber:main',
            'count_up_server=forth_study.count_up_server:main',
            'count_up_client=forth_study.count_up_client:main',
        ],
    },
)