from __future__ import annotations

from .contracts import PoseCandidate, TargetFrame


POSE_LIBRARY = [
    PoseCandidate("P009_CENTER_HALF", "centered_half_body", "front", 1.2, 0.0, 0.4, 170.0, 0.95),
    PoseCandidate("P046_LEFT_THIRD_HALF", "left_third_half_body", "front_left", 2.4, 1.0, 0.4, -147.4, 0.91),
    PoseCandidate("P023_FULL_BODY_FRONT", "full_body_portrait", "front", 1.6, 0.0, 0.4, -180.0, 0.88),
    PoseCandidate("P031_ENV_RIGHT_HALF", "environmental_half_body", "front_right", 2.3, 0.45, 0.5, -11.1, 0.84),
    PoseCandidate("P041_CLOSE_TIGHT", "tight_half_body", "front", 0.9, 0.0, 0.35, 175.0, 0.86),
]


def select_pose(frame: TargetFrame) -> PoseCandidate:
    for candidate in POSE_LIBRARY:
        if candidate.framing_profile == frame.framing_profile:
            return candidate
    return POSE_LIBRARY[0]

