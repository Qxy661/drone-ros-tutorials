from setuptools import find_packages, setup

package_name = "tutorials_09_nav"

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
    description="Waypoint navigation with MAVROS tutorial",
    license="MIT",
    tests_require=["pytest"],
    entry_points={
        "console_scripts": [
            "simple_navigator = tutorials_09_nav.simple_navigator:main"
        ],
    },
)
