#!/usr/bin/env python3
"""
alert_check_rev2.py - rev1 + bull switch (Trading project, 02.01.2027, account A). Speaks only when a warning light or the bull switch changes or an old week / month low is taken.
Matej 30 Dec 2026: "yes" to stopping the daily brief and building this. Information only: no forecast, no trade call.

LIGHT (rule card, MARKET_STATE_FINDINGS_rev1): ON when, at 00:00 UTC of the day, the Binance BTC long/short account ratio ranks above 0.90
  or the 7-day average Coinbase gap ranks 0.10 or lower inside the last 180 days. A message only when ON <-> OFF changes.
BULL SWITCH (Matej 2 Jan 2027 "yes"; CRYPTO_TREND_FINDINGS_rev2): ON when the last daily BTC close (00:00 UTC) is above its 50-day average and that average is higher than 10 days before.
OLD LOW: low of a finished week (Mon-Sun UTC) or month, finished more than 60 days ago, no trade below it since. A message when price trades below it.
Prices: Binance perp daily archive in this repo, then OKX perp hourly candles (Binance futures is blocked on GitHub runners); fallback Binance spot mirror.
Writes data/alert/alert_latest.json (state + message). "message" is empty when there is nothing to say.
"""
import json, os, sys, urllib.request, datetime as dt
import numpy as np, pandas as pd
from zoneinfo import ZoneInfo
COINS = ["BTC", "ETH", "XRP", "BNB", "HYPE", "LTC"]; OLD = 60; OUT = "data/alert/alert_latest.json"; UTC = dt.timezone.utc

def lights(until):
    """daily table; index = day at whose 00:00 UTC the reading is known; only days <= until"""
    m = pd.read_csv("data/BTCUSDT-metrics.csv", usecols=["create_time", "count_long_short_ratio"], low_memory=False)
    s = pd.to_numeric(m.count_long_short_ratio, errors="coerce"); s.index = pd.to_datetime(m.create_time); crowd = s.sort_index().resample("1D").last(); crowd.index += pd.Timedelta("1D")
    def hourly(f): d = pd.read_csv(f, usecols=["open_time", "close"]); return pd.Series(pd.to_numeric(d.close, errors="coerce").values, index=pd.to_datetime(d.open_time, unit="ms")).sort_index()
    a, b = hourly("data/extra/coinbase-BTC-USD-1h.csv"), hourly("data/extra/BTCUSDT-spot-1h.csv")
    a, b = a[~a.index.duplicated()], b[~b.index.duplicated()]; gap = ((a / b.reindex(a.index) - 1) * 100).dropna().resample("1D").mean().rolling(7).mean(); gap.index += pd.Timedelta("1D")
    rank = lambda x: x.rolling(180, min_periods=120).rank(pct=True)
    t = pd.DataFrame({"crowd": rank(crowd), "cb": rank(gap)}).dropna(); t = t[t.index <= pd.Timestamp(until)]; t["on"] = (t.crowd > .90) | (t.cb <= .10); return t

def daily(sym):
    d = pd.read_csv(f"data/{sym}USDT-1d.csv", usecols=["open_time", "low"]); d.index = pd.to_datetime(d.open_time, unit="ms"); s = d.low.astype(float).sort_index(); s = s[~s.index.duplicated()]
    full = pd.date_range(s.index[0], s.index[-1]); miss = full.difference(s.index); f = f"data/extra/{sym}USDT-spot-1h.csv"
    if len(miss) and os.path.exists(f):      # a day missing in the archive (28 Oct 2026): spot low
        h = pd.read_csv(f, usecols=["open_time", "low"]); h.index = pd.to_datetime(h.open_time, unit="ms"); s = pd.concat([s, h.low.astype(float).resample("1D").min().reindex(miss).dropna()]).sort_index()
    return s

def bull(until):
    """last finished day before `until`: close, 50-day average, switch"""
    d = pd.read_csv("data/BTCUSDT-1d.csv", usecols=["open_time", "close"]); c = pd.Series(d.close.astype(float).values, index=pd.to_datetime(d.open_time, unit="ms")).sort_index(); c = c[~c.index.duplicated()]; c = c[c.index < pd.Timestamp(until)]
    c = c.reindex(pd.date_range(c.index[0], c.index[-1])); miss = c.index[c.isna()]
    if len(miss):                            # a day missing in the archive (28 Oct 2026): spot close
        h = pd.read_csv("data/extra/BTCUSDT-spot-1h.csv", usecols=["open_time", "close"]); h.index = pd.to_datetime(h.open_time, unit="ms"); c = c.fillna(h.close.astype(float).resample("1D").last().reindex(miss)).ffill()
    m = c.rolling(50).mean(); return {"on": bool(c.iloc[-1] > m.iloc[-1] and m.iloc[-1] > m.iloc[-11]), "day": str(c.index[-1].date()), "close": float(c.iloc[-1]), "avg": float(m.iloc[-1]), "rising": bool(m.iloc[-1] > m.iloc[-11])}

def open_old_lows(low, asof):
    """old, untaken week / month lows from daily lows up to asof (last complete day)"""
    low = low[low.index <= asof]; out = {}
    for tf, key in (("month", low.index.to_period("M").to_timestamp()), ("week", low.index - pd.to_timedelta(low.index.weekday, unit="D"))):
        for start, g in low.groupby(key):
            end = start + (pd.offsets.MonthBegin(1) if tf == "month" else pd.Timedelta("7D"))          # first moment after the period
            if start < low.index[0] or end > asof + pd.Timedelta("1D") or (asof + pd.Timedelta("1D") - end).days <= OLD: continue
            v = g.min(); after = low[low.index >= end]
            if len(after) and after.min() < v: continue
            k = f"{v:.8g}"; out.setdefault(k, {"lvl": float(v), "tf": tf, "start": str(start.date())})
    return out

def get(u):
    for _ in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (alert-check)"}), timeout=25) as r: return json.loads(r.read())
        except Exception as e: err = repr(e)[:120]
    ERR.append(f"{u.split('?')[0]}: {err}")

ERR = []
def live(sym, since):
    """(lowest trade since the archive end, last price, source)"""
    ms = int(since.timestamp() * 1000); j = get(f"https://www.okx.com/api/v5/market/candles?instId={sym}-USDT-SWAP&bar=1H&limit=300")
    if j and j.get("data"):
        r = [x for x in j["data"] if int(x[0]) >= ms]; return (min(float(x[3]) for x in r), float(j["data"][0][4]), "OKX") if r else (None, float(j["data"][0][4]), "OKX")
    k = get(f"https://data-api.binance.vision/api/v3/klines?symbol={sym}USDT&interval=1h&startTime={ms}&limit=1000")
    return (min(float(x[3]) for x in k), float(k[-1][4]), "Binance spot") if k else (None, None, None)

num = lambda v: f"{v:,.0f}" if v >= 1000 else (f"{v:,.2f}" if v >= 10 else f"{v:.4f}")
day = lambda s: pd.Timestamp(s).strftime("%d.%m.%Y")

def decide(prev, L, lows, now_txt, B=None):
    """pure logic, also used by the replay test. L = newest light row; lows = {coin: {open, seen_low, px}}. Returns (events, state)"""
    st = {"light_on": bool(L["on"]), "light_day": L["day"], "crowd_rank": round(L["crowd"], 2), "cb_rank": round(L["cb"], 2), "old_lows": {}, "told": {}}; ev = []
    if prev and prev.get("light_on") is not None and prev["light_on"] != st["light_on"]: ev.append({"kind": "light", "on": st["light_on"]})
    if B:
        if prev and prev.get("bull") and B["day"] < prev["bull"]["day"]: B = prev["bull"]
        st["bull"] = B
        if prev and prev.get("bull") and prev["bull"]["on"] != B["on"]: ev.append({"kind": "bull", "on": B["on"]})
    for c, d in lows.items():
        before = (prev or {}).get("old_lows", {}).get(c, {}); cand = {**before, **d["open"]}
        taken = {k: v for k, v in cand.items() if (d["seen_low"] is not None and d["seen_low"] < v["lvl"]) or (k in before and k not in d["open"])}
        told = set((prev or {}).get("told", {}).get(c, [])); new = {k: v for k, v in taken.items() if k not in told}      # each low is told once
        if prev and new: ev.append({"kind": "low", "coin": c, "taken": sorted(new.values(), key=lambda v: -v["lvl"]), "px": d["px"]})
        st["told"][c] = sorted((told | set(taken)) & set(d["open"])); st["old_lows"][c] = {k: v for k, v in d["open"].items() if k not in taken and k not in told}
    return ev, st

def text(ev, st, lows, first):
    why = [w for ok, w in ((st["crowd_rank"] > .9, f"the crowd is very long (rank {st['crowd_rank']*100:.0f} of 100 in the last 180 days)"), (st["cb_rank"] <= .1, f"Coinbase trades at an unusual discount (rank {st['cb_rank']*100:.0f} of 100)")) if ok]
    out = []; on = "ON, because " + " and ".join(why) if st["light_on"] else "OFF"
    for e in ev:
        if e["kind"] == "light": out.append(f"Warning light is now {on}. " + ("Your card: no new longs, no adds." if e["on"] else "Your card allows drop longs again, if the other rules fit.") + f" Reading of {pd.Timestamp(st['light_day'], tz='UTC').tz_convert(ZoneInfo('Europe/Bratislava')).strftime('%d.%m.%Y, %H:%M')}.")
        elif e["kind"] == "bull":
            b = st["bull"]; w = f"BTC closed at {num(b['close'])} on {day(b['day'])}, " + ("above" if b["close"] > b["avg"] else "below") + f" its 50-day average of {num(b['avg'])}, and the average is " + ("rising" if b["rising"] else "not rising") + "."
            out.append(f"Bull switch is now {'ON' if e['on'] else 'OFF'}. {w} " + ("The trend basket now counts on paper. About half of these switches last a week or less, so this is not a reason to buy on its own." if e["on"] else "The trend basket is out on paper. For the score, write 'trend paper score' in a Trading chat."))
        else:
            t = e["taken"]; out.append(f"{e['coin']} traded below {'an old low' if len(t) == 1 else f'{len(t)} old lows'}: " + ", ".join(f"{num(v['lvl'])} ({v['tf']} of {day(v['start'])})" for v in t[:3]) + (f" and {len(t)-3} more" if len(t) > 3 else "") + (f". Price now {num(e['px'])}." if e["px"] else "."))
    if any(e["kind"] == "low" for e in ev): out.append("What history says: buying often comes within a day after a low this old, but price fell another 2% before it rose 2% in about 6 of 10 cases."); 
    if any(e["kind"] == "low" for e in ev) and not any(e["kind"] == "light" for e in ev): out.append(f"Warning light: {on}.")
    if first:
        n = [f"{c} {num(max(v['lvl'] for v in s.values()))}" for c, s in st["old_lows"].items() if s]; out.append(f"The alert is running. Warning light: {on}. Nearest old lows below price: " + (", ".join(n) if n else "none") + ". From now on you only hear from it when something changes.")
    return "\n".join(out)

def main():
    now = dt.datetime.now(UTC); L = lights(now.date()); r = L.iloc[-1]; row = {"on": r.on, "crowd": r.crowd, "cb": r.cb, "day": str(L.index[-1].date())}
    prev = json.load(open(OUT))["state"] if os.path.exists(OUT) else None; lows = {}; src = {}
    if prev and row["day"] < prev["light_day"]: row = {"on": prev["light_on"], "crowd": prev["crowd_rank"], "cb": prev["cb_rank"], "day": prev["light_day"]}
    for c in COINS:
        d = daily(c); end = d.index[-1]; lo, px, s = live(c, (end + pd.Timedelta("1D")).tz_localize("UTC")); lows[c] = {"open": open_old_lows(d, end), "seen_low": lo, "px": px}; src[c] = {"archive_end": str(end.date()), "live": s, "price": px}
    ev, st = decide(prev, row, lows, now, bull(now.date())); msg = text(ev, st, lows, prev is None)
    lag = (now.date() - pd.Timestamp(row["day"]).date()).days; warn = [f"light reading is {lag} days old"] if lag > 2 else []; blag = (now.date() - pd.Timestamp(st["bull"]["day"]).date()).days; warn += [f"bull switch reading is {blag} days old"] if blag > 3 else []; warn += [f"no live price for {c}" for c in COINS if lows[c]["px"] is None]
    os.makedirs(os.path.dirname(OUT), exist_ok=True); res = {"run_utc": now.strftime("%Y-%m-%d %H:%M:%S"), "script": "alert_check_rev2.py", "message": msg, "warnings": warn, "events": ev, "state": st, "sources": src, "errors": ERR}
    json.dump(res, open(OUT, "w"), indent=1); print(json.dumps(res, indent=1))
    if ev or prev is None:
        with open("data/alert/alert_log_rev1.csv", "a") as f: f.write(f"{res['run_utc']},\"{msg.replace(chr(34), chr(39)).replace(chr(10), ' | ')}\"\n")

if __name__ == "__main__": main()
