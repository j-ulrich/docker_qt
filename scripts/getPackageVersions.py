#!/usr/bin/env python3

import subprocess
import re
from typing import List

installedPackagesList: List[str] = subprocess.run(['apt', 'list', '--installed'], capture_output=True, check=True, encoding='utf-8').stdout.split('\n')[ : -1]

interestedPackages = {
	'python3': 'Python',
	'qt6-base-dev': 'Qt',
	'g++': 'GCC/G++',
	'cmake': 'CMake',
	'qbs': 'Qbs',
	'doxygen': 'Doxygen',
	'gcovr': 'gcovr',
	'lcov': 'lcov',
	'openjdk-21-jre-headless': 'OpenJDK JRE',
}

skipPreamble = True

for installedPackage in installedPackagesList:

	if installedPackage == 'Listing...':
		skipPreamble = False
		continue

	if skipPreamble:
		continue

	packageInfo = installedPackage.split( ' ' )
	packageName = packageInfo[0].split( '/' )[0]
	packageVersion = re.match( r"(\d+:)?(?P<version>\d+(?:\.\d+)*)", packageInfo[1] ).group( 'version' )

	if packageName in interestedPackages:
		print( f'{interestedPackages[packageName]} {packageVersion}' )