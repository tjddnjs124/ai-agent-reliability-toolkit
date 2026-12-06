"""Run a reproducible synthetic workflow without external services."""
import json
from reliability import append, head, verify, gate, validate_knowledge

def main():
    benchmark = gate([.8,.9,.7],[.85,.9,.75])
    graph = validate_knowledge({"report":["source"],"source":[]})
    chain = append(append([], {"benchmark":benchmark}), {"knowledge":graph})
    anchor = head(chain)
    report = {"fixture":"synthetic-not-model-performance",
              "benchmark":benchmark,"knowledge":graph,"head":anchor,
              "chain_verified":verify(chain,anchor),
              "truncation_detected":not verify(chain[:-1],anchor)}
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if all([benchmark["passed"],graph["passed"],report["chain_verified"],report["truncation_detected"]]) else 1
if __name__ == "__main__": raise SystemExit(main())
