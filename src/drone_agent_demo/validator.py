from __future__ import annotations

from typing import Any

from .contracts import FORBIDDEN_CONTROL_FIELDS, MissionRequest, PerceptionResult, TargetFrame


class ValidationError(ValueError):
    pass


def _find_forbidden_fields(value: Any, prefix: str = "") -> list[str]:
    found: list[str] = []
    if isinstance(value, dict):
        for key, nested in value.items():
            path = f"{prefix}.{key}" if prefix else key
            if key in FORBIDDEN_CONTROL_FIELDS:
                found.append(path)
            found.extend(_find_forbidden_fields(nested, path))
    elif isinstance(value, list):
        for idx, nested in enumerate(value):
            found.extend(_find_forbidden_fields(nested, f"{prefix}[{idx}]"))
    return found


def parse_fixture(payload: dict[str, Any]) -> tuple[MissionRequest, PerceptionResult]:
    mission = payload.get("mission_request", {})
    perception = payload.get("vlm_output", {})

    forbidden = sorted(set(_find_forbidden_fields(perception)))
    if forbidden:
        raise ValidationError(f"forbidden control fields found: {forbidden}")

    text = str(mission.get("text", "")).strip()
    mission_mode = str(mission.get("mission_mode", "precision")).strip().lower()
    reference_image = bool(mission.get("reference_image", False))
    if mission_mode not in {"quick", "precision", "director"}:
        raise ValidationError(f"unsupported mission_mode: {mission_mode}")
    if not text:
        raise ValidationError("mission_request.text is required")

    person_visible = bool(perception.get("person_visible", False))
    composition_score = float(perception.get("composition_score", 0.0))
    raw_frames = perception.get("selected_target_frames", [])
    if not isinstance(raw_frames, list):
        raise ValidationError("vlm_output.selected_target_frames must be a list")

    selected_frames: list[TargetFrame] = []
    for index, item in enumerate(raw_frames):
        if not isinstance(item, dict):
            raise ValidationError(f"selected_target_frames[{index}] must be an object")
        selected_frames.append(
            TargetFrame(
                frame_id=str(item.get("frame_id", f"frame_{index+1}")),
                framing_profile=str(item.get("framing_profile", "centered_half_body")),
                subject_position=str(item.get("subject_position", "center")),
                viewpoint=str(item.get("viewpoint", "front")),
            )
        )

    if mission_mode == "director" and len(selected_frames) != 3:
        raise ValidationError("director mode requires exactly three selected_target_frames")
    if mission_mode != "director" and len(selected_frames) != 1:
        raise ValidationError("quick/precision mode requires exactly one selected_target_frame")
    if not person_visible:
        raise ValidationError("person_visible must be true for this public-safe portrait demo")

    return (
        MissionRequest(text=text, mission_mode=mission_mode, reference_image=reference_image),
        PerceptionResult(
            person_visible=person_visible,
            composition_score=composition_score,
            selected_target_frames=selected_frames,
            quality=dict(perception.get("quality", {})),
        ),
    )
