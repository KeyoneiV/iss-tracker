from setuptools import setup, find_packages

setup(
    name='iss-location-tracker',
    version='0.1.0',
    author='Keyonei Victory',
    author_email='vkeyonei@gmail.com',
    description='A simple Python library to get the current location of the International Space Station.',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    url='https://github.com/KeyoneiV/iss-tracker',
    packages=find_packages(),
    install_requires=[
        'requests',
    ],
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.6',
)