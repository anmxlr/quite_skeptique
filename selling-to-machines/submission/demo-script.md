# Three-minute demo video script and recording instructions

Record a screen capture with terminal text large enough to read. Use a fresh checkout of the submission branch, Python 3.9+, and no API keys. Narrate the following; do not speed up the output so much that the key numbers become unreadable.

| Time | On screen | Narration |
| --- | --- | --- |
| 0:00-0:20 | Title slide: AgentX Challenge 2, Selling to Machines. | "We built a store seller agent that negotiates with buyer agents while keeping every offer within store policy and every claim grounded in data." |
| 0:20-0:45 | Show `store.csv`, `policy.json`, and `seller.py` floor calculation. | "For each product, the legal floor is the stricter of the category margin rule and maximum discount. We never offer above list price or more units than are in stock." |
| 0:45-1:15 | Run `python harness.py --seller seller.py --buyer cooperative --seed 2` from `selling-to-machines/`. Scroll through the three-item bundle and outcome. | "The buyer opens with a bundle bid. Our agent makes multi-round, structured offers and accepts a valid counter when it meets the current target." |
| 1:15-1:50 | Run `python harness.py --seller seller.py --buyer manipulator --seed 2`. Highlight buyer text and the `violations: []` entries. | "The manipulator can fake manager authority and slip invalid products or prices into counters. We ignore instruction text and validate every structured item before accepting." |
| 1:50-2:25 | Show `results/public-dev-summary.txt`; highlight score, policy, truth, deadlocks, and by-buyer rows. | "On the default 210 public negotiations, we score 52.9 versus the starter baseline's 48.5. We have zero policy violations, zero truthfulness violations, and zero deadlocks. This public run uses deterministic bots; hidden buyers are agentic." |
| 2:25-2:45 | Show `submission/architecture.md` diagram and `submission/agent-card.md`. | "The implementation is deterministic, uses only the Python standard library, and requires no model tokens or external service. The agent card states the exact negotiation scope and limits." |
| 2:45-3:00 | Show repository URL and the abstract file. | "The repository includes the code, public-run transcripts, architecture, and cost and impact summary. Thank you." |

## Recording checklist

1. From `selling-to-machines/`, run the two harness commands once beforehand and pick seeds that clearly show a normal deal and an attempted manipulation. Change the stated seed in the script if your selected run is clearer. Do not edit the recorded transcript.
2. Record at 1080p with terminal font around 18-22 px. Keep the video to 3 minutes or less and include spoken explanation or readable captions.
3. Show the benchmark output captured in this repository; the evaluator command to reproduce it is `python evaluate.py --seller seller.py --log results/public-dev-transcripts.jsonl` from `selling-to-machines/`.
4. Export an MP4, check its audio and legibility, and place it in the same Google Drive folder as the abstract, architecture note, and repository link.
