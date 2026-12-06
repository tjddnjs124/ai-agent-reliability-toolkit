# AI Agent Reliability Toolkit

A dependency-free Python prototype for auditing AI-assisted research workflows. It contains an evidence hash chain, paired benchmark regression gate, and knowledge-reference validator. Built with AI assistance; this is a new demonstration, not evidence of historic public OSS adoption.

## Reproduce locally (Python 3.10+)

```sh
python3 -m unittest -v
python3 demo.py
```

The demo uses synthetic inputs only. It demonstrates regression decisions, broken-reference detection and tamper evidence; it does not benchmark any LLM.

## Design and limits

- Evidence: canonical JSON + SHA-256 previous-hash links. An externally trusted head is necessary to detect truncation or wholesale rewriting. This is not an authenticated signature or durable database.
- Evaluation: matched, higher-is-better scalar scores with a fixed mean-difference tolerance. Not statistical significance, not a calibrated confidence interval.
- Knowledge: checks references in an explicit graph, not the truth of referenced claims.
- No network access, credentials, private datasets, trading strategies or external packages in the implementation.

## Planned Grok evaluation

Evaluate Grok-assisted code and research agents on fixed tasks with deterministic tests, paired baselines, failure labels and reproducible evidence. Publish only sanitized synthetic fixtures and aggregate results; no private account data. Grok integration is planned, not implemented or claimed as measured.
