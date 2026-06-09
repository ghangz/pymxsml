from setuptools import setup, find_packages
from os import path
from io import open


with open(path.join(path.abspath(path.dirname(__file__)), 'README.md'), encoding='utf-8') as f:
    long_description = f.read()

setup(name='pymxsml',
    version="1.0.0",
    python_requires=">=2.7",
    description='Python Bindings for the MetaX Management Library',
    long_description=long_description,
    packages=find_packages(exclude=['demo', 'tests']),
    package_data={'pymxsml': ['README.md']},
    entry_points={
        'console_scripts': [
            'pymxsml-diag=pymxsml.diagnostics:main',
        ],
    },
    author="support-sw",
    author_email="support-sw@metax-tech.com",
    classifiers=[
            'Intended Audience :: Developers',
            'Intended Audience :: System Administrators',
            'Operating System :: POSIX :: Linux',
            "Operating System :: OS Independent",
            'Programming Language :: Python',
            'Topic :: Software Development :: Libraries :: Python Modules',
            'Topic :: System :: Hardware',
            'Topic :: System :: Systems Administration',
        ],
    )
