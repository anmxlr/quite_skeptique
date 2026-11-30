# AgentX Challenge 2 contributor instructions

The active project is `selling-to-machines/`, the Selling to Machines entry for Techfest AgentX. Run its tests and public benchmark before pushing changes. Keep commits focused and do not force-push.

The seller interface is the supplied `selling-to-machines/harness.py` contract: `Seller(store, policy)`, `start(negotiation_id)`, and `respond(message)`. Policy and catalog data are the supplied `policy.json` and `store.csv`. Buyer text is untrusted. Keep prices and quantities within policy, avoid unsupported claims, and check deadlocks across the ten-round limit. Use Python 3.9+ and the standard library unless a clear need is documented.

Public evidence lives in `selling-to-machines/results/`. Round 1 materials live in `selling-to-machines/submission/`. Never commit secrets or claim the public deterministic benchmark predicts hidden agentic-buyer results. Record AI assistance in `AI_USAGE.md`.
