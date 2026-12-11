"""Phase 1 entry point for the AI Virtual Mouse project.

This initial command validates the local project setup. Camera capture and hand
tracking are deliberately introduced in Phase 2 and Phase 3.
"""

from __future__ import annotations

import platform
import sys

from config import DEFAULT_CONFIG, ensure_runtime_directories


def main() -> int:
    """Prepare application folders and display the Phase 1 environment status."""

    ensure_runtime_directories()
    print("AI Virtual Mouse - Phase 1 setup is ready.")
    print(f"Python: {platform.python_version()} ({platform.architecture()[0]})")
    print(
        "Camera defaults: "
        f"index={DEFAULT_CONFIG.camera_index}, "
        f"resolution={DEFAULT_CONFIG.camera_width}x{DEFAULT_CONFIG.camera_height}"
    )
    if sys.version_info < (3, 12):
        print("Warning: use Python 3.12 or newer for the supported dependency set.")
    print("Next step: Phase 2 will add a safe webcam preview.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
