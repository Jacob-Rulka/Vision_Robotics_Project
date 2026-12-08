#!/usr/bin/env python3
"""Standalone wrapper to launch the ROS2 image saver node."""

from pathlib import Path
import sys

_PACKAGE_ROOT = Path(__file__).resolve().parents[1]
if str(_PACKAGE_ROOT) not in sys.path:
    sys.path.insert(0, str(_PACKAGE_ROOT))

from camera_pkg.save_images import main  # noqa: E402


if __name__ == '__main__':
    main()
