from setuptools import setup, find_packages

setup(
    name='iss-tracker',
    version='0.1.0',
    author='Your Name',
    author_email='your.email@example.com',
    description='A simple Python library to get the current location of the International Space Station.',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    url='https://github.com/your-username/iss-tracker',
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