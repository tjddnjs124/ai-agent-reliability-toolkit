"""Offline evidence chain and benchmark gate."""
import hashlib
import json
import math

def digest(record):
    return hashlib.sha256(json.dumps(record, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()).hexdigest()

def append(chain, payload):
    record = {"previous": chain[-1]["hash"] if chain else "0"*64, "payload": payload}
    return chain + [dict(record, hash=digest(record))]

def verify(chain):
    previous = "0"*64
    for record in chain:
        if set(record) != {"previous", "payload", "hash"} or record["previous"] != previous:
            return False
        if digest({"previous": previous, "payload": record["payload"]}) != record["hash"]:
            return False
        previous = record["hash"]
    return True

def gate(baseline, candidate, tolerance=0.0):
    if not baseline or len(baseline) != len(candidate) or not math.isfinite(tolerance) or tolerance < 0:
        raise ValueError("Invalid paired benchmark")
    if not all(math.isfinite(x) for x in [*baseline, *candidate]):
        raise ValueError("Non-finite measurement")
    delta = math.fsum(c-b for b,c in zip(baseline,candidate))/len(baseline)
    return {"mean_delta": delta, "passed": delta >= -tolerance}
