#!/usr/bin/env python3

import subprocess
from pathlib import Path


subprocess.run( [ "docker", "run",
				 "--rm",
				 "-v", str( Path.cwd().joinpath( "scripts" ) )+":/opt/scripts",
				 "julrich/docker_qt",
				 "python3", "/opt/scripts/getPackageVersions.py" ], check=True )
