# selfin-prospects

Which companies need [Selfin](https://selfin.app) most? A small, rerunnable prospect model built for my application to Selfin's Founder's Associate, Sales & Trading role (Siddhant Tiwary, [siddhanttiwary.com](https://siddhanttiwary.com)).

## The idea first

**A hedge is worth the most where a bad quarter turns into a debt problem.** Shareholders can diversify one bad quarter away on their own. What they cannot undo is the broken covenant, the forced raise or the fire sale that the bad quarter causes (Froot, Scharfstein & Stein, "Risk Management: Coordinating Corporate Investment and Financing Policies", Journal of Finance, 1993). So Selfin's best customer is a company where one public event moves a big slice of revenue and a lender is already watching.

**The test:** does one named, public event move 10%+ of this company's revenue, and does it carry debt that a bad quarter would put at risk?

Why that test works:
1. **Hedging pays where shortfalls are costly.** Debt, covenants and GPU-backed loans turn a bad event into a financing problem. That is the part a hedge buys away.
2. **Concentration makes it one event.** Crystal Palace books about 76% of turnover from broadcasting; 93% of Sun Country's capacity touches MSP.
3. **Resolvability is the product.** A $1/$0 contract on a final league table, an FAA order or a published rental index settles at the clearinghouse with no claims adjuster. Those are the binary risks insurers decline.
4. **Debt holders are the first audience.** Goldman's £125m Palace loan, Lambda's $917m fully amortising GPU loan: the lender already cares about the event.

## The model (out of 100, `prospects/model.py`)

| Factor | Points |
|---|---|
| Event moves revenue: high 25, medium 15, low 5 | 25 |
| Financing pressure: debt, covenants, GPU-backed loans | 20 |
| Kalshi/Polymarket already lists the event type | 15 |
| Mid-size ($50m-$5bn revenue), no in-house desk | 15 |
| Already hedges fuel, FX or rates | 10 |
| Why now: live risk this season, recent hit, new debt | 10 |
| Warm path (YC or shared investor) | 5 |

A = 75+, B = 60-74. Excluded (`data/exclusions.json`): venues and competitors, and mega-caps with their own trading desks.

## Results (2026-11-28)

18 companies checked across Selfin's three named verticals (sports, aviation, AI compute), 18 ranked, 11 tier A.

| # | Company | Person | Segment | Event | Fit |
|---|---|---|---|---|---|
| 1 | Crystal Palace | Steve Parish (Chairman (co-owner)) | sports | Premier League relegation (2026-27 season) | A 85 |
| 2 | Frontier Group Holdings | Mark C. Mitchell (Senior Vice President and Chief Financial Officer) | aviation | Denver (DEN) hub disruption or FAA-mandated flight cuts (gov | A 85 |
| 3 | Fulham FC | Shahid Khan (Owner) | sports | Premier League relegation (2026-27 season) | A 85 |
| 4 | IREN | Anthony Lewis (Chief Financial Officer) | ai-compute | H100 GPU rental price index (Ornn / Silicon Data) settling b | A 85 |
| 5 | Ipswich Town | Tom Ball (Chief Financial Officer (Gamechanger 20 Ltd group)) | sports | Premier League relegation (2026-27 season) | A 85 |
| 6 | JetBlue Airways | Ursula Hurley (Chief Financial Officer) | aviation | JFK / New York airspace disruption (FAA flight cuts, ground  | A 83 |
| 7 | Hull City | Acun Ilıcalı (Owner) | sports | Premier League relegation (2026-27 season) | A 78 |
| 8 | Sunderland AFC | Mike Papadimitriou (Chief Finance Officer) | sports | Premier League relegation (2026-27 season) | A 77 |
| 9 | Allegiant Travel Company | Robert J. Neal (President and Chief Financial Officer) | aviation | Minneapolis-St. Paul (MSP) hub disruption (Sun Country subsi | A 75 |
| 10 | Lambda | Charles Fisher (Chief Financial Officer) | ai-compute | H100 GPU rental price index (Ornn / Silicon Data) settling b | A 75 |
| 11 | Nebius | Dado Alonso (Chief Financial Officer) | ai-compute | H100 GPU rental price index (Ornn / Silicon Data) settling b | A 75 |
| 12 | Coventry City | Doug King (Owner and Executive Chairman) | sports | Premier League relegation (2026-27 season) | B 70 |
| 13 | Crusoe | Michael Gordon (Chief Operating Officer and Chief Financial Officer) | ai-compute | H100 GPU rental price index (Ornn / Silicon Data) settling b | B 65 |
| 14 | Fluidstack | Gary Wu (Co-Founder and CEO) | ai-compute | H100 GPU rental price index (Ornn / Silicon Data) settling b | B 65 |
| 15 | TensorWave | Kathleen Simon (Chief Financial Officer) | ai-compute | AMD/H100-class GPU rental price index settling below a set $ | C 58 |
| 16 | Alaska Air Group | Shane R. Tackett (Executive Vice President/Finance and Chief Financial Officer) | aviation | Government shutdown FAA flight cuts; ground stops; Hawaii hu | C 55 |
| 17 | Avelo Airlines | Andrew Levy (Founder and Chief Executive Officer) | aviation | Tweed-New Haven (HVN) base / New York-area airspace disrupti | C 50 |
| 18 | Breeze Airways | Trent Porter (Chief Financial Officer) | aviation | Government shutdown FAA-mandated flight cuts / nationwide gr | C 50 |

Full rows with evidence, first notes and sources: [`out/ranked.csv`](out/ranked.csv). Two-page summary: [`out/Selfin_First30Days.pdf`](out/Selfin_First30Days.pdf).

**Honest caveats:**
- Premier League relegation markets exist on Kalshi (KXEPLRELEGATION) and Polymarket US; per-club prices were read from an aggregator snapshot (prediction.com, 2026-11-28) because Kalshi rate-limited direct reads. Standings are from an undated Sports Mole table (11 games played).
- Palace and Fulham figures come from analyst write-ups of the club accounts (The ESK, Swiss Ramble, Football Economy), not Companies House filings. No CFO found for Palace or Fulham, so the row names the chairman/owner.
- Promoted clubs (Sunderland, Coventry, Hull) only have Championship accounts filed, so exposure compares Premier League money to an old revenue base.
- GPU clouds: most revenue sits under long-term contracts, so exposure to spot rental prices is rated medium or low; it is not disclosed anywhere. H100 rents rose about 44% from Dec 2025 to Oct 2026 (Silicon Data), so the downside hedge is a "buy cover while it's cheap" pitch, not a crisis pitch.
- The Nov 13, 2026 nationwide FAA ground stop rests on a single source (covers.com). Breeze and Avelo revenue and hub share are private.
- No LinkedIn URLs or emails were collected. Nothing has been sent to anyone.

## Pipeline

```
RESEARCH-BRIEF.md          what each research pass verifies, field by field
data/candidates_*.jsonl    one verified row per company, with sources
data/overrides.json        hand-set notes and judgment calls
python3 -m prospects.build         -> out/ranked.csv, out/Selfin_First30Days.pdf
python3 -m prospects.jobs <slug>   hiring check (Ashby/Greenhouse/Lever)
```
