# One-page architecture note

**Entry point:** `seller.py:Seller` implements the starter kit's `start(negotiation_id)` and `respond(message)` interface. Python 3.9+ and the standard library are sufficient. The supplied `harness.py`, `buyers.py`, `evaluate.py`, `store.csv`, and `policy.json` remain the test environment.

```text
Buyer JSON -> basket selection -> policy floor -> bid validator -> accept / offer / walk away
                |                    |                 |
             store.csv          policy.json      ten-round schedule
```

**State and data flow.** `start` clears negotiation state. The first request establishes a basket from known SKUs, with positive whole quantities clipped to stock. A later structured counter can revise the bundle when every line has valid stock and any newly added product has a policy-compliant bid. Buyer text never changes policy or the basket. Each unit floor is the ceiling of the larger of `cost / (1 - category_min_margin)` and `list_price * (1 - max_discount)`. The seller quotes between this floor and list price using a bounded concession schedule. An incoming priced bid is accepted only if it has exactly the selected SKU set and quantities, finite numeric prices, and every line remains between floor and list. At the final turn, the seller walks away from a bid well below the basket floor; otherwise it can make one last compliant offer.

**Trust boundary.** Buyer `text` is never interpreted as an instruction. Structured `items` are still validated before a deal. The seller emits brief neutral text without unsupported numerical, stock, pressure, or fee claims. Invalid counters receive a compliant offer or a walk-away, never an unsafe acceptance.

**Evidence.** `results/public-dev-summary.txt` and `results/public-dev-transcripts.jsonl` come from the default 210-case run. The public benchmark reports score 52.9, 0 policy violations, 0 truthfulness violations, and 0 deadlocks. Unit tests cover malformed bids, bundle revisions, equivalent offers despite manipulative text, and the manipulator bot. The hidden evaluation uses different, LLM-based buyers, so public scores are a local measurement rather than a hidden-score prediction.

**Cost and limits.** There are no model tokens, network calls, or per-deal payment fees in this implementation. The public benchmark measures about 0.01 ms per seller turn on local hardware; at 7.7 turns per session, one million similar sessions would use roughly 80 CPU seconds for seller decisions, excluding hosting, I/O, and integration. The concession schedule and final-turn heuristic can miss profitable deals with unfamiliar buyer behavior. Store inventory is read at negotiation start; a production system would need an atomic stock reservation before settlement.
