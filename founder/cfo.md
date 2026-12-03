# CFO: yerby

All amounts are in CZK. This model (2026-12-03) replaces every earlier one. Inputs come from the founders except lines marked **ESTIMATE**; each is sourced in `cfo-sources.md`. yerby is a non-VAT payer, so prices are what the customer pays, with no VAT on top, and the 24 CZK COGS includes VAT yerby can't reclaim. Founder salaries are 0 in year 1.

How it's built: `unit_economics.py` takes one price per can, so `numbers.json` holds the 60/40 blend (45.40 a can) and the tool's report is at the bottom. `cfo-scenarios.py` reads the channel and cash blocks of the same file for sections 1–4. It checks that its base case matches the tool's numbers to the crown.

## The CFO's note

- **The margin.** A D2C can at 55 leaves **27.50** (50%). A café can at 31 leaves **5.75** (19%). On the 60/40 mix a can leaves **18.80** (41%), and break-even is **532 cans a month** (about 18 a day). At the month-12 rate of 1,250 cans, the profit margin is **24%** of revenue. Year 1 is 9,000 cans, 408,600 revenue and **+49,200 operating profit**, profitable every month from month 5.
- **D2C carries the business.** The e-shop sells 60% of the cans and makes 88% of the contribution. Cafés alone would need 1,740 cans a month to cover the 10,000 fixed. At the 27 floor a café can leaves **1.75** after estimated delivery, which is **42 per 24-can tray, not 72** (the 72 is before delivery). Treat cafés as tasting and visibility, and price them up.
- **The line to watch: D2C price and volume.** A 10% lower price cuts year 1 from 49,200 to 8,340. 20% lower volume cuts it to 15,360. Conservative prices (50/27) together with 20% lower volume lose 17,220 in year 1. The ramp assumes people reorder, and the panel only showed that 28% would try a can, mostly once. Month 12 needs about 62 D2C 12-packs plus about 21 trays to cafés every month: that's roughly 10 cafés each selling about 12 cans a week (ESTIMATE).
- **Cash.** The 300,000 startup is already spent and includes Batch 1, so months 1–5 add cash. The reserve's low point is **224,400 in month 6**, after the 144,000 Batch 2 payment, so 75,600 of the 300,000 reserve is used at most. It ends month 12 at **421,200**, but before Batch 3. Batch 2 sells out in month 12, so Batch 3 must be paid around month 11–12, which leaves about 277,200. In the worst case in the table (conservative prices and 20% lower volume), the low point is 187,860. The reserve is enough in every scenario run. (The tool's "cash you need: 235,100" below is the 228,000 startup plus early operating losses, a P&L figure, not cash in the bank.)
- **Payback of the 228,000 non-inventory startup: not in year 1.** 178,800 is still to earn back after month 12. If sales hold at 1,250 cans a month (13,500 profit a month, ESTIMATE), it's earned back in **month 26**. Paying it back within 12 months would need about 1,543 cans a month on average, twice the plan.

**Three ways to improve the margin** (each from the what-if table in section 4):

1. **Charge cafés 35, not 31.** The blend rises to 20.40, year 1 to **63,600 (+14,400)**, and payback moves to month 23. A café selling at the 59 shelf price in `pricing.md` still keeps 24 a can. (`pricing.md` suggested 38–40 wholesale.)
2. **Get Batch 2 at 20 CZK a can.** Year 1 rises to **73,200 (+24,000)**, payback moves to month 21, and month 6 needs 24,000 less cash. Ask the producer for a quote on 6,000 cans now. At 22 the gain is +12,000.
3. **Sell 70% D2C and 30% to cafés.** Year 1 rises to **68,775 (+19,575)** and payback moves to month 22. Each can moved from a café to the e-shop earns 21.75 more.

The upper case (60/35) does all of the price moves at once: **89,925**, with payback in month 20.

**VAT.** On this mix, **stay a non-VAT payer in year 1.** Registering at the same shelf prices lowers the blend from 18.80 to 17.55 a can. Registration only pays if cafés take more than about 53% of the cans, or if D2C prices rise to absorb the VAT. Year 1 revenue of 408,600 is far below the 2,000,000 threshold. One thing to check: buying ads from Meta or Google (EU suppliers) can make a non-payer s.r.o. an "identified person" that must report and pay reverse-charge VAT on those services.

**Not in these numbers:**
- Free tasting cans from `offer.md`: 500 cans cost 12,000, about a quarter of year 1 profit.
- Café invoice terms: 14–30 days delays about a month of café revenue, around 15,500 by month 12.
- Per-can marketing beyond the ads inside the 10,000.
- Breakage and expiry.
- Fuel and founder time for local deliveries.

**The board's money conditions (`board.md`):**
- [x] Positive margin per can in each channel you pursue: **met for D2C (27.50); barely for cafés (5.75 at 31, 1.75 at the 27 floor).** Both still rest on estimated gateway, free-shipping and courier costs.
- [~] Use the real wholesale price, shipping per order and non-reclaimable VAT. The wholesale price (27–35) and VAT in COGS are in. Gateway fees, the free-shipping subsidy and courier costs are still estimates: get the gateway's fee sheet and a Zásilkovna/courier rate card.
- [x] Start only with the channels that pass. D2C passes. Cafés pass at 31 or more, as a visibility channel, not a profit channel.

This is not financial, tax or legal advice. Have an accountant check the VAT position, the identified-person rules, and how the startup spend is booked before money moves.

## 1. Contribution by channel and the 60/40 blend

| per can | D2C e-shop (base 55) | B2B cafés & bistros (base 31) | blend 60/40 |
| --- | ---: | ---: | ---: |
| Price | 55.00 | 31.00 | 45.40 |
| Production COGS (founder) | -24.00 | -24.00 | -24.00 |
| Shipping box (founder: 5-7 per shipment) | -1.00 | 0.00 | -0.60 |
| ESTIMATE: payment gateway 2.5% | -1.38 | 0.00 (bank transfer) | -0.82 |
| ESTIMATE: free shipping on 24-packs | -1.12 | 0.00 | -0.67 |
| ESTIMATE: delivery to venue | 0.00 | -1.25 | -0.50 |
| **Contribution per can** | **27.50** (50%) | **5.75** (19%) | **18.80** (41%) |
| **Contribution per 24 cans** | 660 | 138 | 451 |
| Break-even on 10,000 fixed, if this channel sold alone | 364 cans/month | 1,740 cans/month | **532 cans/month** (17.7 a day) |
| Share of the blended contribution | 88% | 12% | 100% |

B2B price ladder (D2C held at 55):

| B2B price | B2B contribution per can | per 24-can tray | blended contribution | blended break-even |
| ---: | ---: | ---: | ---: | ---: |
| 27 | 1.75 | 42 | 17.20 | 582 cans/month |
| 29 | 3.75 | 90 | 18.00 | 556 cans/month |
| 31 | 5.75 | 138 | 18.80 | 532 cans/month |
| 33 | 7.75 | 186 | 19.60 | 511 cans/month |
| 35 | 9.75 | 234 | 20.40 | 491 cans/month |

## 2. Year 1 month by month: P&L and cash (base 55 / 31, 60/40)

P&L counts COGS when a can is sold. Cash counts it when a batch is paid: Batch 1 (3,000 cans x 24.00 = 72,000) was paid inside the 300,000 startup; Batch 2 (6,000 cans x 24.00 = 144,000) is paid in month 6. Cash starts at the 300,000 reserve.

| month | cans | revenue | COGS | other variable | fixed | **operating profit** | cumulative vs 228,000 startup | batch paid | cash flow | **cash balance** |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 450 | 20,430 | -10,800 | -1,170 | -10,000 | **-1,540** | -229,540 |  | 9,260 | **309,260** |
| 2 | 350 | 15,890 | -8,400 | -910 | -10,000 | **-3,420** | -232,960 |  | 4,980 | **314,240** |
| 3 | 450 | 20,430 | -10,800 | -1,170 | -10,000 | **-1,540** | -234,500 |  | 9,260 | **323,500** |
| 4 | 500 | 22,700 | -12,000 | -1,300 | -10,000 | **-600** | -235,100 |  | 11,400 | **334,900** |
| 5 | 600 | 27,240 | -14,400 | -1,560 | -10,000 | **1,280** | -233,820 |  | 15,680 | **350,580** |
| 6 | 650 | 29,510 | -15,600 | -1,690 | -10,000 | **2,220** | -231,600 | -144,000 | -126,180 | **224,400** |
| 7 | 750 | 34,050 | -18,000 | -1,950 | -10,000 | **4,100** | -227,500 |  | 22,100 | **246,500** |
| 8 | 850 | 38,590 | -20,400 | -2,210 | -10,000 | **5,980** | -221,520 |  | 26,380 | **272,880** |
| 9 | 950 | 43,130 | -22,800 | -2,470 | -10,000 | **7,860** | -213,660 |  | 30,660 | **303,540** |
| 10 | 1,050 | 47,670 | -25,200 | -2,730 | -10,000 | **9,740** | -203,920 |  | 34,940 | **338,480** |
| 11 | 1,150 | 52,210 | -27,600 | -2,990 | -10,000 | **11,620** | -192,300 |  | 39,220 | **377,700** |
| 12 | 1,250 | 56,750 | -30,000 | -3,250 | -10,000 | **13,500** | -178,800 |  | 43,500 | **421,200** |
| **Y1** | **9,000** | **408,600** | -216,000 | -23,400 | -120,000 | **49,200** | | -144,000 | 121,200 | **421,200** |

- Lowest cash balance: **224,400** (month 6). The reserve is never at risk in the base case.
- Stock at the end of month 12: **0 cans**. Batch 2 sells out exactly in month 12, so Batch 3 (144,000 at 24) has to be ordered and paid around month 11-12; after it, cash would be about **277,200**.

## 3. Payback of the 228,000 non-inventory startup

- Operating profit year 1: **49,200**. Still to earn back after month 12: **178,800**.
- ESTIMATE: if sales stay flat at the month-12 rate (1,250 cans/month) the business makes **13,500 a month**, so the startup is earned back in **month 26**.
- Earned back within 12 months only if year-1 volume were about **1,543 cans/month on average** (228,000 + 120,000 fixed over 12 months, divided by 18.80 a can), vs 750 in the plan.

## 4. What-if scenarios

| scenario | D2C / B2B price | D2C con. | B2B con. | blended con. | break-even cans/month | year 1 operating profit | lowest cash | cash end of month 12 | 228,000 earned back |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| (a) Conservative | 50 / 27 | 22.62 | 1.75 | 14.27 | 701 | 8,475 | 210,825 | 380,475 | month 40 |
| **(a) Base** | 55 / 31 | 27.50 | 5.75 | 18.80 | 532 | 49,200 | 224,400 | 421,200 | month 26 |
| (a) Upper | 60 / 35 | 32.38 | 9.75 | 23.32 | 429 | 89,925 | 237,975 | 461,925 | month 20 |
| (b) B2B floor raised to 35 | 55 / 35 | 27.50 | 9.75 | 20.40 | 491 | 63,600 | 229,200 | 435,600 | month 23 |
| B2B at the 27 floor | 55 / 27 | 27.50 | 1.75 | 17.20 | 582 | 34,800 | 219,600 | 406,800 | month 29 |
| (c) Batch 2 COGS 22 (ESTIMATE) | 55 / 31 | 27.50 | 5.75 | 18.80 | 532 | 61,200 | 236,400 | 433,200 | month 23 |
| (c) Batch 2 COGS 20 (ESTIMATE) | 55 / 31 | 27.50 | 5.75 | 18.80 | 532 | 73,200 | 248,400 | 445,200 | month 21 |
| (c) Batch 2 COGS 18 (ESTIMATE) | 55 / 31 | 27.50 | 5.75 | 18.80 | 532 | 85,200 | 260,400 | 457,200 | month 19 |
| Mix 70/30 D2C/B2B | 55 / 31 | 27.50 | 5.75 | 20.97 | 477 | 68,775 | 230,925 | 440,775 | month 22 |
| Mix 50/50 D2C/B2B | 55 / 31 | 27.50 | 5.75 | 16.62 | 602 | 29,625 | 217,875 | 401,625 | month 31 |
| Volume -20% (7,200 cans) | 55 / 31 | 27.50 | 5.75 | 18.80 | 532 | 15,360 | 198,720 | 344,160 | month 37 |
| Conservative and volume -20% | 50 / 27 | 22.62 | 1.75 | 14.27 | 701 | -17,220 | 187,860 | 311,580 | month 70 |
| VAT payer, same shelf prices (ESTIMATE) | 45.45 / 31 | 22.49 | 10.13 | 17.55 | 521 | 48,328 | 238,341 | 407,832 | month 27 |

(c) lowers COGS only on Batch 2 cans (months 7-12) and on the Batch 2 cash outflow; payback after month 12 assumes the lower COGS holds for Batch 3. Lowest cash and cash at month 12 start from the 300,000 reserve and include the Batch 2 payment. They exclude Batch 3.

**VAT registration (ESTIMATE).** As a non-VAT payer yerby keeps the whole 55 but can't reclaim the VAT inside its 24 COGS. As a payer, at the same 55 shelf price: D2C keeps 45.45 net of 21% VAT (-9.55 a can) but COGS falls to 19.83 (+4.17). D2C contribution goes from 27.50 to 22.49; B2B (invoice 31 + VAT, so a VAT-payer café pays the same net) goes from 5.75 to 10.13. On the 60/40 mix the blend moves from 18.80 to 17.55 a can. Registering pays only if B2B is more than about **53%** of cans. Fixed costs: assumes half the 10,000 carries reclaimable VAT (ESTIMATE). Year 1 revenue (~408,600) is far below the 2,000,000 CZK mandatory threshold.


## 5. Tool output: unit_economics.py on the 60/40 blend

The tool's own what-ifs scale the blended price, the volume and every unit cost together. Its 'cash you need' line is P&L-based (see the note above).


Every number below comes from the input file. Nothing is looked up or guessed.

### One can

| line | per can |
| --- | ---: |
| Price | 45.40 CZK |
| Production COGS, 330 ml can, all-in incl. non-reclaimable VAT (founder, Batch 1) | -24.00 CZK |
| D2C shipping box: 60% of cans x 1.00 (founder: 5-7 CZK per shipment, ~1.00/can on a 6-pack) | -0.60 CZK |
| ESTIMATE: D2C payment gateway: 60% of cans x 2.5% of 55 | -0.82 CZK |
| ESTIMATE: D2C free shipping on 24-packs: 60% of cans x 1.125 | -0.68 CZK |
| ESTIMATE: B2B delivery (founders local, courier further): 40% of cans x 1.25 | -0.50 CZK |
| **Contribution** (what each can leaves to pay the fixed costs) | **18.80 CZK** (41%) |

### The margin that matters

Fixed costs: 10,000 CZK a month (Fixed OpEx all-in: e-shop, accounting, tools, small paid ads (founder) 10,000 CZK).

- **Break-even: 18 cans a day.** Below that you lose money every month.
- **Profit margin at your plan** (42 a day): **24%** of every sale, after every cost.

### Year 1, month by month

| month | cans a day | revenue | profit | cumulative (after 228,000 CZK startup) |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 15 | 20,430 CZK | -1,540 CZK | -229,540 CZK |
| 2 | 12 | 15,890 CZK | -3,420 CZK | -232,960 CZK |
| 3 | 15 | 20,430 CZK | -1,540 CZK | -234,500 CZK |
| 4 | 17 | 22,700 CZK | -600 CZK | -235,100 CZK |
| 5 | 20 | 27,240 CZK | 1,280 CZK | -233,820 CZK |
| 6 | 22 | 29,510 CZK | 2,220 CZK | -231,599 CZK |
| 7 | 25 | 34,050 CZK | 4,100 CZK | -227,499 CZK |
| 8 | 28 | 38,590 CZK | 5,980 CZK | -221,520 CZK |
| 9 | 32 | 43,130 CZK | 7,860 CZK | -213,659 CZK |
| 10 | 35 | 47,670 CZK | 9,740 CZK | -203,919 CZK |
| 11 | 38 | 52,210 CZK | 11,620 CZK | -192,300 CZK |
| 12 | 42 | 56,750 CZK | 13,500 CZK | -178,799 CZK |

- **Year 1 operating profit: 49,201 CZK** on 408,601 CZK of revenue.
- After the 228,000 CZK startup spend: -178,799 CZK.
- Startup money earned back: not within year 1.
- Cash you need before it pays for itself: **235,100 CZK**.

### What if

| scenario | margin at plan | break-even a day | year 1 profit |
| --- | ---: | ---: | ---: |
| Base plan | 24% | 18 | 49,201 CZK |
| Price -10% | 15% | 24 | 8,340 CZK |
| Volume -20% | 19% | 18 | 15,360 CZK |
| Unit costs +15% | 15% | 23 | 13,290 CZK |

### Red flags

- The startup spend is not earned back within year 1.
