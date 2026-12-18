"""AP-14 step 3 (copied from factory FAC-431): read aacps-ai-policy's recall.context_command back as the dispatcher does, and run one launch's call.

Loads this checkout's seldon.yaml with seldon's own loader (`seldon.config.load_project_config`), calls
`seldon.core.recall.context_settings` on it, then `context_launch` once on AP-14's task file with a session log
directory under this evidence directory. Prints one JSON object: the settings, and the launch record without the
sections' lines (as `dispatch_launched.context` records it) plus the sections' headings.

Usage: /opt/anaconda3/bin/python docs/evidence/context_manager_key/read_back.py
"""
import json
import sys
from pathlib import Path

from seldon.config import load_project_config
from seldon.core import qc as QC
from seldon.core import recall as RC

ROOT = Path(__file__).resolve().parents[3]
TASK = ROOT / "cc_tasks" / "2026-12-13_AP-14_aacps_ai_policys_launches_call_the_context_manager.md"
RUN = Path(__file__).resolve().parent / "run"


def main() -> int:
    config = load_project_config(ROOT)
    settings = RC.context_settings(config)
    if settings is None:
        print(json.dumps({"settings": None, "error": "recall.context_command is unset"}, indent=2))
        return 1
    RUN.mkdir(parents=True, exist_ok=True)
    ctx = RC.context_launch(config, task_file=TASK, repository=QC.repository_name(ROOT), session_log_dir=RUN,
                            cwd=ROOT)
    out = {"settings": settings, "repository": QC.repository_name(ROOT),
           "record": RC.context_event_fields(ctx),
           "headings": [s["heading"] for s in ctx.get("sections") or []]}
    print(json.dumps(out, indent=2))
    return 0 if not ctx.get("error") else 2


if __name__ == "__main__":
    sys.exit(main())
