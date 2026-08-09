from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from drone_agent_demo.planner import build_dry_run_from_fixture


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: python3 demo.py <fixture.json>")
        return 2

    fixture_path = Path(sys.argv[1]).resolve()
    result = build_dry_run_from_fixture(fixture_path)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

