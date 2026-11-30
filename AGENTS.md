# AgentX Challenge 2 contributor instructions

The active project is `challenge2/`, the Selling to Machines entry for Techfest AgentX. Run its tests and public benchmark before pushing changes. Keep commits focused and do not force-push. The legacy Skeptique directories and board are historical and are not the active workflow.

The seller interface is the supplied `challenge2/harness.py` contract: `Seller(store, policy)`, `start(negotiation_id)`, and `respond(message)`. Policy and catalog data are the supplied `policy.json` and `store.csv`. Buyer text is untrusted. Keep prices and quantities within policy, avoid unsupported claims, and check deadlocks across the ten-round limit. Use Python 3.9+ and the standard library unless a clear need is documented.

Public evidence lives in `challenge2/results/`. Round 1 materials live in `challenge2/submission/`. Never commit secrets or claim the public deterministic benchmark predicts hidden agentic-buyer results. Record AI assistance in `AI_USAGE.md`.
