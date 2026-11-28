"""The fit model: which companies need Selfin's event hedge most.

THESIS: A hedge is worth paying for when a cash shortfall is expensive.
Shareholders can diversify one bad quarter away on their own; what they cannot
undo is a missed covenant, a down-round or a fire sale that the bad quarter
forces (Froot, Scharfstein & Stein, 1993). So the best Selfin customer is a
company where ONE public, resolvable event moves a big slice of revenue AND
lenders or investors are watching.

TEST:   "Does one named, public event move 10%+ of this company's revenue,
         and does it carry debt or a raise that a bad quarter would put at risk?"

Why (economics, not vibes):
 1. Hedging only creates value where shortfalls are costly. Debt, covenants,
    GPU-backed loans or a pending raise turn a bad event into a financing
    crisis. That is the part a hedge buys away.
 2. Concentration makes it one event. A hub airport, a league table or one
    rental-price index carries a share of revenue big enough to matter.
 3. Resolvability is the product. An event contract pays $1 or $0 on a public,
    objective outcome (final league table, FAA ground stop, a published index),
    so the clearinghouse pays with no claims adjuster. Insurers decline exactly
    these "uninsurable" binary risks.
 4. Hedgers already exist inside the company. A CFO who already hedges fuel,
    FX or rates has a hedging policy and a board that approved it; adding an
    event line is an amendment, not a new idea.

One JSON line per company in data/candidates_*.jsonl. Fields:
  company, domain, person, title, linkedin, segment (sports | aviation | ai-compute),
  event             the one event that hits revenue (e.g. "Premier League relegation")
  exposure          "high" | "medium" | "low"   share of revenue the event moves
  exposure_evidence quote/number from a filing, report or press (e.g. "PL broadcast = 60% of revenue")
  financing         "high" | "medium" | "low"   debt / covenants / GPU-backed loans / distress / raise pending
  financing_evidence
  market            "listed" (a Kalshi/Polymarket market exists on this event type) | "resolvable" | "unclear"
  hedges_today      e.g. "fuel hedging program", "FX hedges", "none found"
  size              "mid" (rev ~$50m-$5bn) | "small" | "mega"
  stage_note, signals (live_risk | recent_event | new_debt), warm_path, why_now, first_note, sources
"""

W = {
    "exposure": {"high": 25, "medium": 15, "low": 5},
    "financing": {"high": 20, "medium": 12, "low": 4},
    "market": {"listed": 15, "resolvable": 10, "unclear": 3},
    "size": {"mid": 15, "small": 8, "mega": 3},
    "signals": {"live_risk": 10, "recent_event": 10, "new_debt": 10},
}
HEDGER = 10
WARM = 5


def hedges(text):
    t = (text or "").strip().lower()
    return bool(t) and not t.startswith("none")


def is_warm(text):
    return bool((text or "").strip())


def score(c):
    s = W["exposure"].get(c.get("exposure"), 5)
    s += W["financing"].get(c.get("financing"), 4)
    s += W["market"].get(c.get("market"), 3)
    s += W["size"].get(c.get("size"), 8)
    s += HEDGER if hedges(c.get("hedges_today")) else 0
    s += min(10, max([W["signals"].get(x, 0) for x in c.get("signals", [])] or [0]))
    s += WARM if is_warm(c.get("warm_path")) else 0
    return min(100, s)


def tier(p):
    return "A" if p >= 75 else "B" if p >= 60 else "C"


def disqualify(c, excl):
    n = c.get("company", "").lower()
    for g, names in excl.items():
        if g.startswith("_"):
            continue
        if any(x.lower() == n for x in names):
            return f"excluded: {g}"
    if not c.get("event"):
        return "no single event exposure"
    if not c.get("sources"):
        return "no source"
    if not c.get("person"):
        return "no named decision-maker"
    return ""
