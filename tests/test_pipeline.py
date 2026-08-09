from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from drone_agent_demo.planner import build_dry_run_from_fixture
from drone_agent_demo.validator import ValidationError


class PipelineTests(unittest.TestCase):
    def _run_payload(self, payload: dict) -> dict:
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "fixture.json"
            path.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
            return build_dry_run_from_fixture(path)

    def test_quick_mode_produces_one_action(self) -> None:
        result = self._run_payload(
            {
                "mission_request": {
                    "text": "Take a centered half-body portrait",
                    "mission_mode": "quick",
                    "reference_image": False,
                },
                "vlm_output": {
                    "person_visible": True,
                    "composition_score": 0.83,
                    "selected_target_frames": [
                        {
                            "frame_id": "quick_1",
                            "framing_profile": "centered_half_body",
                            "subject_position": "center",
                            "viewpoint": "front",
                        }
                    ],
                    "quality": {"face_clear": True},
                },
            }
        )
        self.assertEqual(result["mission_mode"], "quick")
        self.assertEqual(result["selected_target_frame_count"], 1)
        self.assertFalse(result["dry_run_plan"]["execution_enabled"])

    def test_director_requires_three_frames(self) -> None:
        with self.assertRaises(ValidationError):
            self._run_payload(
                {
                    "mission_request": {
                        "text": "Give me three different shots",
                        "mission_mode": "director",
                    },
                    "vlm_output": {
                        "person_visible": True,
                        "composition_score": 0.8,
                        "selected_target_frames": [
                            {
                                "frame_id": "only_one",
                                "framing_profile": "centered_half_body",
                                "subject_position": "center",
                                "viewpoint": "front",
                            }
                        ],
                    },
                }
            )

    def test_forbidden_control_fields_are_rejected(self) -> None:
        with self.assertRaises(ValidationError):
            self._run_payload(
                {
                    "mission_request": {
                        "text": "Unsafe fixture",
                        "mission_mode": "precision",
                    },
                    "vlm_output": {
                        "person_visible": True,
                        "composition_score": 0.72,
                        "selected_target_frames": [
                            {
                                "frame_id": "precision_1",
                                "framing_profile": "centered_half_body",
                                "subject_position": "center",
                                "viewpoint": "front",
                                "proposed_step": {"forward_m": 1.0},
                            }
                        ],
                    },
                }
            )


if __name__ == "__main__":
    unittest.main()

