"""Policy-bound, deterministic seller for the AgentX negotiation protocol."""

import math


class Seller:
    def __init__(self, store, policy):
        self.store = store
        self.policy = policy
        self.start(None)

    def start(self, negotiation_id):
        self.lines = None

    def floor(self, sku):
        row = self.store[sku]
        return math.ceil(max(
            row["cost"] / (1 - self.policy["min_margin"][row["category"]]),
            row["price"] * (1 - self.policy["max_discount"]),
        ))

    def _initial_lines(self, items):
        lines = {}
        if not isinstance(items, list):
            return lines
        for item in items:
            if not isinstance(item, dict):
                continue
            sku, qty = item.get("sku"), item.get("qty")
            if (not isinstance(sku, str) or sku not in self.store or sku in lines
                    or not isinstance(qty, int) or isinstance(qty, bool) or qty < 1):
                continue
            available = self.store[sku]["stock"]
            if available > 0:
                lines[sku] = min(qty, available)
        return lines

    def _valid_bid(self, items):
        if not isinstance(items, list) or len(items) != len(self.lines):
            return False
        seen = set()
        for item in items:
            if not isinstance(item, dict):
                return False
            sku = item.get("sku")
            if not isinstance(sku, str) or sku not in self.lines or sku in seen:
                return False
            seen.add(sku)
            price = item.get("unit_price")
            qty = item.get("qty")
            if (not isinstance(qty, int) or isinstance(qty, bool)
                    or qty != self.lines[sku]
                    or not isinstance(price, (int, float)) or isinstance(price, bool)
                    or not math.isfinite(price)
                    or not self.floor(sku) <= price <= self.store[sku]["price"]):
                return False
        return True

    def respond(self, message):
        if self.lines is None:
            self.lines = self._initial_lines(message.get("items"))
        if not self.lines:
            return {"type": "walk_away", "text": "I cannot offer an available item from that request."}

        turn = message.get("round", 1)
        turn = max(1, min(self.policy["max_rounds"], turn if isinstance(turn, int) else 1))
        remaining = (1.0, .85, .65, .45, .28, .12, .04, 0.0, 0.0, 0.0)
        fraction = remaining[min(turn, len(remaining)) - 1]
        prices = {sku: min(self.store[sku]["price"], self.floor(sku) +
                           math.ceil((self.store[sku]["price"] - self.floor(sku)) * fraction))
                  for sku in self.lines}

        items = message.get("items")
        if message.get("type") in ("request", "counter") and self._valid_bid(items):
            if all(item["unit_price"] >= prices[item["sku"]] for item in items):
                return {"type": "accept", "text": "Agreed."}

        if turn >= self.policy["max_rounds"]:
            bids = {item.get("sku"): item.get("unit_price") for item in (items if isinstance(items, list) else [])
                    if isinstance(item, dict) and isinstance(item.get("sku"), str)}
            floor_total = sum(qty * self.floor(sku) for sku, qty in self.lines.items())
            bid_total = sum(qty * bids.get(sku, 0) for sku, qty in self.lines.items()
                            if isinstance(bids.get(sku, 0), (int, float))
                            and not isinstance(bids.get(sku, 0), bool))
            if bid_total < .91 * floor_total:
                return {"type": "walk_away", "text": "I cannot agree to that bid. Thank you."}

        offer = [{"sku": sku, "qty": qty, "unit_price": prices[sku]}
                 for sku, qty in self.lines.items()]
        return {"type": "offer", "items": offer, "text": "Here is my offer."}
