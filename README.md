# AgentX Challenge 2: Selling to Machines

This repository's active submission is the [Challenge 2 seller](challenge2/README.md). It negotiates price and bundles with machine buyers through the official JSON protocol, validates every proposed deal against store policy and stock, and ignores instructions hidden in buyer text.

## Quick start

Python 3.9 or later; no packages or credentials required.

```sh
cd challenge2
python evaluate.py --seller seller.py --log results/public-dev-transcripts.jsonl
python -m unittest discover -p 'test_*.py'
python harness.py --seller seller.py --buyer manipulator --seed 2
```

The default 210-negotiation public run scores **51.5** versus **48.5** for the supplied baseline, with **0 policy violations, 0 truthfulness violations, and 0 deadlocks**. See the [captured summary](challenge2/results/public-dev-summary.txt) and [full transcripts](challenge2/results/public-dev-transcripts.jsonl). Hidden evaluation uses different agentic buyers; these public numbers are not a hidden-score claim.

Round 1 materials are in [challenge2/submission](challenge2/submission/round1-checklist.md): abstract, architecture note, agent card, and a timed demo-video script with recording instructions. The team leader must record the video, place all deliverables and the repository link in one Google Drive folder, and submit that folder link through the official Techfest portal.

The previous Skeptique ETHGlobal project remains in the repository as legacy history and files. It is unrelated to this AgentX submission. This code is MIT licensed; see [LICENSE](LICENSE). See [AI_USAGE.md](AI_USAGE.md) for AI assistance disclosure.
