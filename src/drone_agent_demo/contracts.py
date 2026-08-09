from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


FORBIDDEN_CONTROL_FIELDS = {
    "forward_m",
    "right_m",
    "up_m",
    "turn_right_deg",
    "suggested_movement",
    "proposed_step",
    "takeoff",
    "land",
    "arm",
    "ros_goal",
    "setpoint_raw",
}


@dataclass
class MissionRequest:
    text: str
    mission_mode: str
    reference_image: bool = False


@dataclass
class TargetFrame:
    frame_id: str
    framing_profile: str
    subject_position: str
    viewpoint: str


@dataclass
class PerceptionResult:
    person_visible: bool
    composition_score: float
    selected_target_frames: list[TargetFrame] = field(default_factory=list)
    quality: dict[str, Any] = field(default_factory=dict)


@dataclass
class PoseCandidate:
    pose_id: str
    framing_profile: str
    viewpoint: str
    forward_m: float
    right_m: float
    up_m: float
    yaw_deg: float
    score: float


@dataclass
class DryRunAction:
    pose_id: str
    forward_m: float
    right_m: float
    up_m: float
    turn_right_deg: float
    score: float


@dataclass
class DryRunPlan:
    mission_mode: str
    pipeline_safe: bool
    execution_enabled: bool
    reason: str
    actions: list[DryRunAction]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

