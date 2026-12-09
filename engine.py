from collections import defaultdict
from datetime import datetime
import re


def review(data):
    if not isinstance(data, list):
        raise ValueError("Records must be a list")
    totals = defaultdict(lambda: [0, 0])
    rows = []
    for flow in data:
        if not isinstance(flow, dict):
            raise ValueError("Each flow must be an object")
        protocol = flow.get("protocol")
        size = flow.get("bytes")
        if not isinstance(protocol, str) or not protocol.strip():
            raise ValueError("Each flow needs a protocol")
        if not re.fullmatch(r"[A-Za-z0-9_-]{1,16}", protocol.strip()):
            raise ValueError("Protocol contains unsupported characters")
        if type(size) is not int or size < 0:
            raise ValueError("Bytes must be a non-negative integer")
        for field in ("source", "destination"):
            value = flow.get(field, "Unknown")
            if not isinstance(value, str) or not re.fullmatch(
                r"[A-Za-z0-9_.:/-]{1,64}", value
            ):
                raise ValueError(field.title() + " must be a host or IP label")
        timestamp = flow.get("timestamp")
        if timestamp:
            try:
                datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
            except (AttributeError, ValueError):
                raise ValueError("Timestamp must be ISO 8601")
        direction = flow.get("direction", "unknown")
        if direction not in ("inbound", "outbound", "unknown"):
            raise ValueError("Direction must be inbound, outbound, or unknown")
        protocol = protocol.upper().strip()
        totals[protocol][0] += 1
        totals[protocol][1] += size
        rows.append(
            [
                timestamp or "Unknown",
                flow.get("source", "Unknown"),
                flow.get("destination", "Unknown"),
                protocol,
                direction.title(),
                size,
            ]
        )
    total_bytes = sum(v[1] for v in totals.values())
    columns = ["Timestamp", "Source", "Destination", "Protocol", "Direction", "Bytes"]
    summary = {
        p: {
            "flows": v[0],
            "bytes": v[1],
            "share": round(100 * v[1] / max(1, total_bytes), 1),
        }
        for p, v in sorted(totals.items())
    }
    return columns, rows, summary
