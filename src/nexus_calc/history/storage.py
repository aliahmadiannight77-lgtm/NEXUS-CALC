"""Persistent calculation history."""

import json
from pathlib import Path
from datetime import datetime, timezone


class History:
    def __init__(self, path=None):
        self.path = Path(path or Path.home() / ".nexus_calc" / "history.json")
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def read(self):
        if not self.path.exists():
            return []

        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
            return data if isinstance(data, list) else []
        except (json.JSONDecodeError, OSError):
            return []

    def add(self, expression, result):
        items = self.read()
        items.append({
            "expression": expression,
            "result": str(result),
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })
        self.path.write_text(
            json.dumps(items, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
