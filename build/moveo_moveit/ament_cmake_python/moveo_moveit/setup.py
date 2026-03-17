from setuptools import find_packages
from setuptools import setup

setup(
    name='moveo_moveit',
    version='1.0.0',
    packages=find_packages(
        include=('moveo_moveit', 'moveo_moveit.*')),
)
