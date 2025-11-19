from setuptools import setup, find_packages

setup(
    name='python-package-demo',
    version='0.0.1',
    description='A toy example package for demonstrating setup.py + src layout',
    author='Yao Yao',
    package_dir={'': 'src'},
    packages=find_packages(where='src'),
    install_requires=[
        "numpy>=1.21",
    ],
    entry_points={
        "console_scripts": [
            "test_exe = python_package_demo.cli.test:main",
        ]
    },
    include_package_data=True,
    package_data={
        "python_package_demo": ["data/*.csv"],
    },
    scripts=["scripts/test_shell.sh"]
)
