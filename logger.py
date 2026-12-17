import json
from pathlib import Path
from datetime import datetime, timezone

def log_event(event, subject="unknown", path="access_logs/events.jsonl"):
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    record = {"timestamp": datetime.now(timezone.utc).isoformat(),
              "event": event, "subject": subject}
    with target.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")
    return record
