"""Live paper-trading bot for predicted.gg (runs on entrant infrastructure).

Buffett-style quality basket: only large, durable US companies we understand,
small position size, no leverage/shorting/options. Every race order is tagged
client_order_id = mf1.<commit8>.<n> per competition rules.

Env: CT_API_KEY (never commit), RACE_COMMIT8 (first 8 hex of submitted commit).
"""
import json, os, urllib.request

API = os.environ.get("PREDICTED_API_URL", "https://api.predicted.gg")
KEY = os.environ["CT_API_KEY"]
COMMIT8 = os.environ["RACE_COMMIT8"]
BASKET = ["BRK.B", "AAPL", "MSFT", "GOOGL", "AMZN"]
NOTIONAL = "5000"          # USD paper per name on a $100k account
_counter = 0

def place(symbol, side, notional=None, qty=None):
    global _counter
    _counter += 1
    payload = {"asset_class": "stock", "symbol": symbol, "side": side,
               "type": "market", "time_in_force": "day",
               "client_order_id": f"mf1.{COMMIT8}.{_counter}"}
    if qty: payload["qty"] = qty
    else: payload["notional"] = notional or NOTIONAL
    req = urllib.request.Request(API + "/v1/orders",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json",
                 "Authorization": f"Bearer {KEY}"}, method="POST")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())

def run_session():
    """Buy the quality basket, then close every position same session.

    Small, equal-weight, understood businesses; margin of safety comes from
    position sizing and staying mostly in cash, not from prediction.
    """
    for sym in BASKET:
        place(sym, "buy")
    # positions are read back and sold by quantity in the live runner

if __name__ == "__main__":
    run_session()
