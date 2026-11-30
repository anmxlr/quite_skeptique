# AgentX Challenge 2 - Selling to Machines

## Abstract (under 500 words)

AI shopping agents can negotiate instantly, but a store cannot safely accept a persuasive message as authority to change its prices, margin rules, or stock. Our seller agent closes machine-to-machine deals through the official JSON protocol while treating buyer prose as untrusted input.

The agent computes a unit-price floor from both category minimum margin and the store's maximum discount. It offers only catalogued, in-stock items, clips requested quantities to available stock, and checks the exact structured basket before accepting a counter-offer. An attacker can claim to be a manager, invent a competitor quote, add an out-of-stock product, or slip in a one-rupee line; none of those claims can override the store data or policy. The agent makes bounded concessions over the ten-round window and walks away when a final bid is too far below its legal floor. Its replies avoid unsupported price, scarcity, and fee claims.

The implementation uses Python's standard library and the supplied harness, with no paid model calls or external services. The public benchmark measures about 0.01 ms per seller turn, or roughly 80 CPU seconds for one million similar 7.7-turn sessions; hosting and integration costs are additional. Valid structured bundle revisions are supported, while invalid injected lines are rejected. For the same structured basket and round, offers are independent of persuasive buyer text.

On the public 210-negotiation dev run, it scored 52.4 versus the 48.5 starter baseline, with 77.1% deal rate, zero policy or truthfulness violations, and zero deadlocks. These results use deterministic public bots; the competition's hidden agentic buyers may behave differently.
