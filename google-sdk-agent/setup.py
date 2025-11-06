from setuptools import setup, find_packages

setup(
    name='google-sdk-agent',
    version='0.1.0',
    author='Your Name',
    author_email='your.email@example.com',
    description='A Python agent that interacts with the Google SDK',
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    install_requires=[
        'google-api-python-client',
        # Add other dependencies here
    ],
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.6',
)