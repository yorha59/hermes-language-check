"""Test bootstrap for standalone hermes-language-check plugin."""
from __future__ import annotations

import os
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent
HERMES_AGENT_REPO = Path(os.environ.get("HERMES_AGENT_REPO", Path.home() / ".hermes" / "hermes-agent"))

if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))
if HERMES_AGENT_REPO.is_dir() and str(HERMES_AGENT_REPO) not in sys.path:
    sys.path.append(str(HERMES_AGENT_REPO))

collect_ignore = ["__init__.py", "jev_shadow.py", "pg_events.py", "jev_calibrate.py", "jev_decide_report.py", "language_rules_distill.py"]
