"""Central configuration for the AI Virtual Mouse application.

Only this module owns default settings. Later phases import these values instead
of scattering magic numbers across gesture and controller modules.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Final


PROJECT_ROOT: Final[Path] = Path(__file__).resolve().parent
LOG_DIRECTORY: Final[Path] = PROJECT_ROOT / "logs"
SCREENSHOT_DIRECTORY: Final[Path] = PROJECT_ROOT / "assets" / "screenshots"


@dataclass(slots=True)
class AppConfig:
    """Runtime settings with conservative defaults for safe first use."""

    camera_index: int = 0
    camera_width: int = 1280
    camera_height: int = 720
    detection_confidence: float = 0.70
    tracking_confidence: float = 0.70
    max_num_hands: int = 1

    cursor_sensitivity: float = 1.0
    smoothing_factor: float = 0.25
    click_distance_threshold: float = 0.045
    gesture_cooldown_seconds: float = 0.60
    scroll_speed: int = 3
    active_frame_margin: int = 100

    enabled_gestures: dict[str, bool] = field(
        default_factory=lambda: {
            "move": True,
            "left_click": True,
            "right_click": True,
            "double_click": True,
            "scroll": True,
            "pause_resume": True,
            "browser_controls": True,
            "window_controls": True,
            "volume_controls": True,
            "screenshot": True,
        }
    )


DEFAULT_CONFIG: Final[AppConfig] = AppConfig()


def ensure_runtime_directories() -> None:
    """Create safe application-owned output folders when the app starts."""

    LOG_DIRECTORY.mkdir(parents=True, exist_ok=True)
    SCREENSHOT_DIRECTORY.mkdir(parents=True, exist_ok=True)
