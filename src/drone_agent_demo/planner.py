from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .contracts import DryRunAction, DryRunPlan
from .pose_library import select_pose
from .validator import parse_fixture


def build_dry_run_from_fixture(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    mission, perception = parse_fixture(payload)

    actions: list[DryRunAction] = []
    for frame in perception.selected_target_frames:
        pose = select_pose(frame)
        actions.append(
            DryRunAction(
                pose_id=pose.pose_id,
                forward_m=pose.forward_m,
                right_m=pose.right_m,
                up_m=pose.up_m,
                turn_right_deg=pose.yaw_deg,
                score=round(pose.score, 3),
            )
        )

    plan = DryRunPlan(
        mission_mode=mission.mission_mode,
        pipeline_safe=True,
        execution_enabled=False,
        reason=(
            "public-safe dry-run only; VLM is constrained to framing outputs and "
            "local logic retains execution authority"
        ),
        actions=actions,
    )
    return {
        "mission_mode": mission.mission_mode,
        "reference_image": mission.reference_image,
        "composition_score": perception.composition_score,
        "selected_target_frame_count": len(perception.selected_target_frames),
        "dry_run_plan": plan.to_dict(),
    }

