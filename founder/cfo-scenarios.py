#!/usr/bin/env python3
"""Channel, cash-flow and what-if tables for yerby, from founder/numbers.json.

unit_economics.py takes one price per can. yerby sells in two channels, pays for
inventory in batches and starts from a cash reserve, so this script adds:
  1. contribution per channel and the 60/40 blend, with break-even
  2. year 1 month by month: P&L and cash from the opening reserve (Batch 2 paid in month 6)
  3. payback of the non-inventory startup spend
  4. the what-ifs the founders asked for, plus VAT registration
Every number comes from numbers.json or a constant marked ESTIMATE below.

    python3 founder/cfo-scenarios.py founder/numbers.json > section.md
"""
import json
import math
import os
import sys

sys.path.insert(0, os.path.expanduser("~/.claude/skills/founder-cfo"))
import unit_economics as ue  # noqa: E402

spec = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "founder/numbers.json", encoding="utf-8"))
CH, CASH = spec["channels"], spec["cash"]
RAMP = spec["ramp_cans_per_month"]
FIXED = sum(i["cost"] for i in spec["fixed_monthly"])
STARTUP = sum(i["cost"] for i in spec["startup"])
B1, B2 = CASH["batch1"], CASH["batch2"]

# VAT registration what-if (ESTIMATE): 21% CZ VAT, shelf prices unchanged for consumers
VAT = 0.21
FIXED_VAT_SHARE = 0.5   # ESTIMATE: half of fixed OpEx carries reclaimable Czech VAT


def k(v):
    return "{:,.0f}".format(round(v))


def k2(v):
    return "{:,.2f}".format(v)


def unit(d2c_price=None, b2b_price=None, cogs=None, mix=None, vat=False):
    d, b = CH["d2c"], CH["b2b"]
    dp = d["price"] if d2c_price is None else d2c_price
    bp = b["price"] if b2b_price is None else b2b_price
    c = d["cogs"] if cogs is None else cogs
    m = CH["mix_d2c"] if mix is None else mix
    box, ship, deliv = d["box_per_can"], d["free_ship_per_can"], b["delivery_per_can"]
    fee = d["fee_pct"] * dp                    # card fees are charged on the gross amount
    if vat:
        dp = dp / (1 + VAT)                    # consumer shelf price now includes VAT
        c, box, ship, deliv = c / (1 + VAT), box / (1 + VAT), ship / (1 + VAT), deliv / (1 + VAT)
        # B2B: invoice the same net price plus VAT; a VAT-payer café's cost is unchanged
    d_var = c + box + fee + ship
    b_var = c + deliv
    price = m * dp + (1 - m) * bp
    var = m * d_var + (1 - m) * b_var
    return {"d2c_price": dp, "b2b_price": bp, "d_var": d_var, "b_var": b_var,
            "d_con": dp - d_var, "b_con": bp - b_var, "price": price, "var": var,
            "con": price - var, "cogs": c, "mix": m}


def year(u, batch2_cogs=None, fixed=FIXED, ramp=RAMP):
    """P&L and cash month by month. Batch 1 is already paid (inside startup)."""
    b2c = B2["cogs"] if batch2_cogs is None else batch2_cogs
    if u.get("vat_cogs_factor"):
        b2c = b2c * u["vat_cogs_factor"]
    non_cogs = u["var"] - u["cogs"]
    cash = CASH["opening_reserve"]
    cum = -STARTUP
    sold, rows, low = 0, [], cash
    for m, q in enumerate(ramp, start=1):
        # FIFO: Batch 1 cans first, then Batch 2
        from_b1 = max(0, min(q, B1["cans"] - sold))
        cogs = from_b1 * u["cogs"] + (q - from_b1) * b2c
        sold += q
        rev = q * u["price"]
        profit = rev - q * non_cogs - cogs - fixed
        buy = B2["cans"] * b2c if m == B2["paid_month"] else 0
        cash_flow = rev - q * non_cogs - fixed - buy
        cash += cash_flow
        cum += profit
        low = min(low, cash)
        rows.append({"m": m, "q": q, "rev": rev, "cogs": cogs, "other": q * non_cogs, "fixed": fixed,
                     "profit": profit, "cum": cum, "buy": buy, "cash_flow": cash_flow, "cash": cash})
    # payback of the non-inventory startup: carry on at the month-12 run rate (ESTIMATE)
    run = ramp[-1] * (u["price"] - (u["var"] - u["cogs"]) - b2c) - fixed
    if cum >= 0:
        payback = next(r["m"] for r in rows if r["cum"] >= 0)
    elif run <= 0:
        payback = None
    else:
        payback = 12 + math.ceil(-cum / run)
    return {"rows": rows, "profit": sum(r["profit"] for r in rows), "rev": sum(r["rev"] for r in rows),
            "cash12": cash, "low": low, "payback": payback, "run": run, "cum12": cum,
            "batch3": B2["cans"] * b2c, "stock_left": B1["cans"] + B2["cans"] - sold}


def be(u, fixed=FIXED):
    return math.inf if u["con"] <= 0 else fixed / u["con"]


base_u = unit()
base = year(base_u)

# cross-check against the CFO tool (same inputs, Batch 2 at the same COGS)
tool = ue.analyse(spec)
assert abs(tool["contribution"] - base_u["con"]) < 0.01, (tool["contribution"], base_u["con"])
assert abs(tool["year1_profit"] - base["profit"]) < 2, (tool["year1_profit"], base["profit"])

L = []
L.append("## 1. Contribution by channel and the 60/40 blend")
L.append("")
d, b = CH["d2c"], CH["b2b"]
L.append("| per can | D2C e-shop (base 55) | B2B cafés & bistros (base 31) | blend 60/40 |")
L.append("| --- | ---: | ---: | ---: |")
L.append("| Price | %s | %s | %s |" % (k2(base_u["d2c_price"]), k2(base_u["b2b_price"]), k2(base_u["price"])))
L.append("| Production COGS (founder) | -%s | -%s | -%s |" % (k2(d["cogs"]), k2(b["cogs"]), k2(d["cogs"])))
L.append("| Shipping box (founder: 5-7 per shipment) | -%s | 0.00 | -%s |" % (k2(d["box_per_can"]), k2(CH["mix_d2c"] * d["box_per_can"])))
L.append("| ESTIMATE: payment gateway 2.5%% | -%s | 0.00 (bank transfer) | -%s |" % (k2(d["fee_pct"] * d["price"]), k2(CH["mix_d2c"] * d["fee_pct"] * d["price"])))
L.append("| ESTIMATE: free shipping on 24-packs | -%s | 0.00 | -%s |" % (k2(d["free_ship_per_can"]), k2(CH["mix_d2c"] * d["free_ship_per_can"])))
L.append("| ESTIMATE: delivery to venue | 0.00 | -%s | -%s |" % (k2(b["delivery_per_can"]), k2((1 - CH["mix_d2c"]) * b["delivery_per_can"])))
L.append("| **Contribution per can** | **%s** (%.0f%%) | **%s** (%.0f%%) | **%s** (%.0f%%) |" % (
    k2(base_u["d_con"]), 100 * base_u["d_con"] / base_u["d2c_price"], k2(base_u["b_con"]),
    100 * base_u["b_con"] / base_u["b2b_price"], k2(base_u["con"]), 100 * base_u["con"] / base_u["price"]))
L.append("| **Contribution per 24 cans** | %s | %s | %s |" % (k(24 * base_u["d_con"]), k(24 * base_u["b_con"]), k(24 * base_u["con"])))
L.append("| Break-even on 10,000 fixed, if this channel sold alone | %s cans/month | %s cans/month | **%s cans/month** (%s a day) |" % (
    k(math.ceil(FIXED / base_u["d_con"])), k(math.ceil(FIXED / base_u["b_con"])),
    k(math.ceil(be(base_u))), "{:.1f}".format(be(base_u) / 30)))
L.append("| Share of the blended contribution | %.0f%% | %.0f%% | 100%% |" % (
    100 * CH["mix_d2c"] * base_u["d_con"] / base_u["con"], 100 * (1 - CH["mix_d2c"]) * base_u["b_con"] / base_u["con"]))
L.append("")
L.append("B2B price ladder (D2C held at 55):")
L.append("")
L.append("| B2B price | B2B contribution per can | per 24-can tray | blended contribution | blended break-even |")
L.append("| ---: | ---: | ---: | ---: | ---: |")
for p in (27, 29, 31, 33, 35):
    u = unit(b2b_price=p)
    L.append("| %d | %s | %s | %s | %s cans/month |" % (p, k2(u["b_con"]), k(24 * u["b_con"]), k2(u["con"]), k(math.ceil(be(u)))))
L.append("")

L.append("## 2. Year 1 month by month: P&L and cash (base 55 / 31, 60/40)")
L.append("")
L.append("P&L counts COGS when a can is sold. Cash counts it when a batch is paid: Batch 1 (%s cans x %s = %s) was paid inside the 300,000 startup; Batch 2 (%s cans x %s = %s) is paid in month %d. Cash starts at the %s reserve." % (
    k(B1["cans"]), k2(B1["cogs"]), k(B1["cans"] * B1["cogs"]), k(B2["cans"]), k2(B2["cogs"]),
    k(B2["cans"] * B2["cogs"]), B2["paid_month"], k(CASH["opening_reserve"])))
L.append("")
L.append("| month | cans | revenue | COGS | other variable | fixed | **operating profit** | cumulative vs 228,000 startup | batch paid | cash flow | **cash balance** |")
L.append("| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
for r in base["rows"]:
    L.append("| %d | %s | %s | -%s | -%s | -%s | **%s** | %s | %s | %s | **%s** |" % (
        r["m"], k(r["q"]), k(r["rev"]), k(r["cogs"]), k(r["other"]), k(r["fixed"]), k(r["profit"]), k(r["cum"]),
        ("-" + k(r["buy"])) if r["buy"] else "", k(r["cash_flow"]), k(r["cash"])))
t = base["rows"]
L.append("| **Y1** | **%s** | **%s** | -%s | -%s | -%s | **%s** | | -%s | %s | **%s** |" % (
    k(sum(r["q"] for r in t)), k(base["rev"]), k(sum(r["cogs"] for r in t)), k(sum(r["other"] for r in t)),
    k(sum(r["fixed"] for r in t)), k(base["profit"]), k(B2["cans"] * B2["cogs"]),
    k(sum(r["cash_flow"] for r in t)), k(base["cash12"])))
L.append("")
L.append("- Lowest cash balance: **%s** (month %d). The reserve is never at risk in the base case." % (
    k(base["low"]), min(base["rows"], key=lambda r: r["cash"])["m"]))
L.append("- Stock at the end of month 12: **%s cans**. Batch 2 sells out exactly in month 12, so Batch 3 (%s at 24) has to be ordered and paid around month 11-12; after it, cash would be about **%s**." % (
    k(base["stock_left"]), k(base["batch3"]), k(base["cash12"] - base["batch3"])))
L.append("")

L.append("## 3. Payback of the 228,000 non-inventory startup")
L.append("")
L.append("- Operating profit year 1: **%s**. Still to earn back after month 12: **%s**." % (k(base["profit"]), k(-base["cum12"])))
L.append("- ESTIMATE: if sales stay flat at the month-12 rate (1,250 cans/month) the business makes **%s a month**, so the startup is earned back in **month %s**." % (
    k(base["run"]), base["payback"] if base["payback"] else "never"))
L.append("- Earned back within 12 months only if year-1 volume were about **%s cans/month on average** (228,000 + 120,000 fixed over 12 months, divided by %s a can), vs 750 in the plan." % (
    k(math.ceil((STARTUP + 12 * FIXED) / 12 / base_u["con"])), k2(base_u["con"])))
L.append("")

L.append("## 4. What-if scenarios")
L.append("")
L.append("| scenario | D2C / B2B price | D2C con. | B2B con. | blended con. | break-even cans/month | year 1 operating profit | lowest cash | cash end of month 12 | 228,000 earned back |")
L.append("| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")


def row(name, u, y, fixed=FIXED):
    L.append("| %s | %s / %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
        name, k2(u["d2c_price"]).rstrip("0").rstrip("."), k2(u["b2b_price"]).rstrip("0").rstrip("."),
        k2(u["d_con"]), k2(u["b_con"]), k2(u["con"]), k(math.ceil(be(u, fixed))), k(y["profit"]), k(y["low"]),
        k(y["cash12"]), ("month %d" % y["payback"]) if y["payback"] else "never"))


row("(a) Conservative", unit(50, 27), year(unit(50, 27)))
row("**(a) Base**", base_u, base)
row("(a) Upper", unit(60, 35), year(unit(60, 35)))
row("(b) B2B floor raised to 35", unit(55, 35), year(unit(55, 35)))
row("B2B at the 27 floor", unit(55, 27), year(unit(55, 27)))
for c in (22, 20, 18):
    row("(c) Batch 2 COGS %d (ESTIMATE)" % c, base_u, year(base_u, batch2_cogs=c))
row("Mix 70/30 D2C/B2B", unit(mix=0.7), year(unit(mix=0.7)))
row("Mix 50/50 D2C/B2B", unit(mix=0.5), year(unit(mix=0.5)))
low_vol = [round(q * 0.8) for q in RAMP]
row("Volume -20% (7,200 cans)", base_u, year(base_u, ramp=low_vol))
row("Conservative and volume -20%", unit(50, 27), year(unit(50, 27), ramp=low_vol))
vu = unit(vat=True)
vu["vat_cogs_factor"] = 1 / (1 + VAT)
vfixed = FIXED - FIXED * FIXED_VAT_SHARE * VAT / (1 + VAT)
row("VAT payer, same shelf prices (ESTIMATE)", vu, year(vu, fixed=vfixed), fixed=vfixed)
L.append("")
L.append("(c) lowers COGS only on Batch 2 cans (months 7-12) and on the Batch 2 cash outflow; payback after month 12 assumes the lower COGS holds for Batch 3. Lowest cash and cash at month 12 start from the 300,000 reserve and include the Batch 2 payment. They exclude Batch 3.")
L.append("")
L.append("**VAT registration (ESTIMATE).** As a non-VAT payer yerby keeps the whole 55 but can't reclaim the VAT inside its 24 COGS. As a payer, at the same 55 shelf price: D2C keeps %s net of 21%% VAT (-%s a can) but COGS falls to %s (+%s). D2C contribution goes from %s to %s; B2B (invoice 31 + VAT, so a VAT-payer café pays the same net) goes from %s to %s. On the 60/40 mix the blend moves from %s to %s a can. Registering pays only if B2B is more than about **%.0f%%** of cans. Fixed costs: assumes half the 10,000 carries reclaimable VAT (ESTIMATE). Year 1 revenue (~%s) is far below the 2,000,000 CZK mandatory threshold." % (
    k2(55 / (1 + VAT)), k2(55 - 55 / (1 + VAT)), k2(24 / (1 + VAT)), k2(24 - 24 / (1 + VAT)),
    k2(base_u["d_con"]), k2(vu["d_con"]), k2(base_u["b_con"]), k2(vu["b_con"]), k2(base_u["con"]), k2(vu["con"]),
    100 * (base_u["d_con"] - vu["d_con"]) / ((base_u["d_con"] - vu["d_con"]) + (vu["b_con"] - base_u["b_con"])),
    k(base["rev"])))
L.append("")
print("\n".join(L))
