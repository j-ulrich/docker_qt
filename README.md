# Dockerfile: Ubuntu Resolute, Qt 6.10

Docker image for building and testing of Qt 6 applications.

Image configuration:
- Ubuntu Resolute (26.04)
- Python 3.14.3
- Qt 6.10.2
	- qmake6
	- qt6-base-dev
	- qt6-base-dev-tools
	- qt6-documentation-tools
	- qt6-declarative-dev
	- qt6-declarative-dev-tools
	- qt6-image-formats-plugins
	- qt6-l10n-tools
	- qt6-translations-l10n
- GCC/G++ 15.2.0
- CMake 4.2.3
- Conan 2.35.0
- Qbs 3.1.2 (default profile: qt-6-10-2-bin)
- Doxygen 1.15.0
- gcovr 7.2
- lcov 2.4
- coverxygen 1.8.2
- Tags files for Qt 6.10 (to link in Doxygen documentation)
- OpenJDK 21 JRE
- SonarQube Scanner 8.5.0.16571 (located at `/opt/sonar-scanner`)


### Other Versions ###
See the [Ubuntu Qt Version Table](https://github.com/j-ulrich/docker_qt/wiki/Ubuntu-Qt-Version-Table) in the project
wiki for an overview of the provided Ubuntu versions along with the corresponding Qt version.