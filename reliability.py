"""Offline, deterministic evidence and evaluation tools. Python 3.10+."""
import hashlib
import json
import math
from collections.abc import Mapping
from statistics import fmean

GENESIS = "0" * 64

def canonical(record):
    return json.dumps(record, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)

def digest(record):
    return hashlib.sha256(canonical(record).encode("utf-8")).hexdigest()

def append(chain, payload):
    if not verify(chain):
        raise ValueError("Cannot extend invalid evidence chain")
    # Snapshot caller-owned data to prevent accidental mutation.
    record = {"previous": chain[-1]["hash"] if chain else GENESIS,
              "payload": json.loads(canonical(payload))}
    return [*json.loads(canonical(chain)), dict(record, hash=digest(record))]

def head(chain):
    return chain[-1]["hash"] if chain else GENESIS

def verify(chain, expected_head=None):
    if not isinstance(chain, list):
        return False
    previous = GENESIS
    try:
        for record in chain:
            if not isinstance(record, Mapping) or set(record) != {"previous", "payload", "hash"}:
                return False
            if record["previous"] != previous:
                return False
            if digest({"previous": previous, "payload": record["payload"]}) != record["hash"]:
                return False
            previous = record["hash"]
        return expected_head is None or previous == expected_head
    except (ValueError, TypeError, OverflowError, RecursionError):
        return False

def gate(baseline, candidate, tolerance=0.0):
    """Higher-is-better paired deterministic regression threshold."""
    if not baseline or len(baseline) != len(candidate):
        raise ValueError("Require nonempty, equally sized paired samples")
    values = [*baseline, *candidate, tolerance]
    if not all(type(x) in (int, float) and math.isfinite(x) for x in values) or tolerance < 0:
        raise ValueError("Require finite numeric measurements and nonnegative tolerance")
    differences = [c-b for b,c in zip(baseline,candidate)]
    if not all(math.isfinite(x) for x in differences):
        raise ValueError("Non-finite paired difference")
    delta = fmean(differences)
    return {"n":len(differences), "mean_delta":delta, "tolerance":tolerance,
            "passed":delta >= -tolerance}

def validate_knowledge(nodes):
    """Validate references in a synthetic knowledge graph; report orphan IDs."""
    if not isinstance(nodes, dict) or not all(isinstance(k,str) and isinstance(v,list) and all(isinstance(x,str) for x in v) for k,v in nodes.items()):
        raise ValueError("Expected mapping of node IDs to lists of referenced IDs")
    missing = sorted({(source,target) for source,refs in nodes.items() for target in refs if target not in nodes})
    return {"passed":not missing, "missing":[list(x) for x in missing]}
