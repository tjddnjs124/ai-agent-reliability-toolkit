# AI Agent Reliability Toolkit
An offline Python prototype for tamper-evident experiment records and paired benchmark regression gates. No external dependencies or API keys.

Run: `python3 -m unittest -v`

The hash chain detects edits and reordering, but not truncation without an independently trusted head hash. The benchmark gate is a deterministic mean-difference threshold, not a statistical significance test. This is a small prototype, not a production security system.

Planned work: persistent receipts, independent head anchoring, statistical calibration, and evaluation of Grok-powered agent workflows.
