#!/usr/bin/env python3
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

log_dir = Path("logs")
log_dir.mkdir(exist_ok=True)
stamp = datetime.now(timezone.utc).isoformat()
(log_dir / "session.log").open("a", encoding="utf-8").write(f"sessionStart {stamp}\n")
print("{}")
