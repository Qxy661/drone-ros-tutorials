from setuptools import find_packages, setup

package_name = "tutorials_06_pid"

setup(
    name=package_name,
    version="0.1.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="tutorials",
    maintainer_email="dev@example.com",
    description="PID controller tutorial",
    license="MIT",
    tests_require=["pytest"],
    entry_points={
        "console_scripts": [
            "pid_node = tutorials_06_pid.pid_node:main"
        ],
    },
)
