from setuptools import find_packages, setup

package_name = "tutorials_10_gesture"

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
    description="Gesture control with MediaPipe tutorial",
    license="MIT",
    tests_require=["pytest"],
    entry_points={
        "console_scripts": [
            "gesture_detector = tutorials_10_gesture.gesture_detector:main",
            "gesture_commander = tutorials_10_gesture.gesture_commander:main"
        ],
    },
)
