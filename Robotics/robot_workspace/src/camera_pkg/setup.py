from setuptools import find_packages, setup

package_name = 'camera_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    package_data={'': ['py.typed']},
    scripts=['scripts/save_imgs.py'],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Ramsundhar Venkadesan',
    maintainer_email='ramairline@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'camera_node = camera_pkg.camera:main',
            'save_images = camera_pkg.save_images:main',
        ],
    },
)
