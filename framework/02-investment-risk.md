# What investment risk means

## The essentials
**Investment risk** is the chance that a portfolio's outcome departs from what its mandate intends: a loss, a shortfall
against its objective or benchmark, or an inability to meet calls on its cash. It arises from the investment decisions
and from how the portfolio is funded. Risks that arise from how the firm operates are owned elsewhere, but what they do
to a portfolio is still read against its mandate.

The mandate is the reference point, in both directions: a portfolio that takes more risk than its mandate intends misses
the promise, and so does one that takes far less. The three kinds of departure are distinct failures with distinct
causes, and each maps to one pillar.

| Pillar | Outcome |
|---|---|
| [Market risk](../pillars/market-risk.md) | Every day, which portfolios carry more or less risk than their mandate intends, absolute or relative, and why |
| [Liquidity risk](../pillars/liquidity-risk.md) | Whether each portfolio can meet plausible calls on its cash in time and at a fair cost, and whether the tools for managing liquidity are ready if it cannot |
| [Performance risk](../pillars/performance-risk.md) | Evidence of whether each portfolio is meeting its objective and whether its returns come from the sources its mandate describes |

The pillars are three questions asked of the same signals, each serving stages of the investment cycle; they are a lens
on the work, not a taxonomy of risks or a set of teams. The most damaging episodes pass through all three, and the
[integrated view](../pillars/integrated-view.md) reads their signals as one web.

The beliefs behind the definition are in the [philosophy](00-philosophy.md).

## Portfolios, funds and mandates
The framework covers open-ended and closed-ended funds and segregated mandates, across strategies: benchmarked
long-only, absolute return and other objective-based, multi-asset, long-short and leveraged, and fixed income and
credit. Funds of funds are read through to their holdings. It calls each a **portfolio**, and says fund or mandate only
where the type matters. **The mandate** is the promise, whatever the vehicle: the objective, benchmark, style, limits,
drawdown tolerance and dealing or withdrawal terms in the governing documents.

Two kinds of portfolio sit outside it, and a third sits outside one pillar:

- **Money market funds,** which follow a specialised regime of their own that governs their market risk, liquidity and
  performance alike.
- **Model portfolios the firm advises on but does not hold,** whose positions and risks sit with the party that
  implements them.
- **Exchange-traded funds** are read under market and performance risk like any other portfolio, but sit outside the
  liquidity pillar, because units are created and redeemed through authorised participants, so the calls on the fund's
  cash do not work as that pillar assumes.

A vehicle whose calls on cash or governing terms differ, such as a fixed-maturity fund or a portfolio sub-managed by
another firm, uses the same pillars with its measures adapted to what calls it faces, and the adaptation is recorded as
a design choice.

## Scope and boundaries
A risk function should be clear about where investment risk ends, so that each risk has one owner and nothing is assumed
to be covered when it is not.

Within scope, and handled inside the pillar workflows:

- **Credit risk** of the holdings, including default and migration, is in [market
  risk](../pillars/market-risk.md#credit-default-and-migration).
- **Concentration, leverage and derivative exposure** are in market risk.
- **Counterparty exposure,** to the firms a portfolio trades with, lends securities to or holds assets through, is in
  market risk.
- **Weak and stale prices** are flagged in liquidity risk; market risk takes prices as fair, and the owner of pricing
  sets and challenges them.
- **The limits of the risk function's own measures,** including any AI step, are tested in every pillar.

At the boundary, and owned elsewhere:

| Risk | What it covers | Why it sits outside |
|---|---|---|
| Operational risk | Errors, systems, processes, outsourcing | Arises from how the firm operates. |
| Compliance | The legal reading of guidelines and regulation, the monitoring of position and eligibility rules, and the breach report for every mandate and regulatory limit | A legal reading; the pillars monitor exposures and risk-measured limits, and route or report breaches. |
| Business risk | Fees, flows into the firm, its own balance sheet | Concerns the firm's results, not the portfolio's. |
| Counterparty approval | Approving which counterparties may be used | Independent of those who trade with them. |
| Pricing | Setting and challenging the prices of holdings | Independent of those who use the prices. |
| Model validation | Independent validation of models across the firm, including the AI steps in the risk function's workflows and the tools it builds in-house | Independent of those who build and use them. |
| Sustainability risk | Environmental, social and governance events that could lower a holding's value, and the portfolio's own sustainability commitments | Owned by a sustainability function; the pillars take its data as an input. |
| Strategy capacity | How much money a strategy can run before its returns suffer | A decision about the investment business, owned by the chief investment officer; liquidity risk's figures and the integrated view's reading of what the firm is paid for are inputs. |

A boundary is not a wall, and it runs both ways. Signals that matter to the owner of an adjacent risk, such as a holding
flagged as unpriceable or a breach that may have a legal reading, are routed to that owner rather than resolved inside
the pillar. And what an adjacent risk does to a portfolio, such as a trade error that changes its holdings or a
counterparty default that cuts its value, is read in the pillars against the mandate, while the cause stays with its
owner.

The risk function measures the consequence however it arose: a loss, a liquidity shortfall or a reading beyond a limit
is a reading like any other, with the same status, owner and deadline. It routes the cause to its owner with the
evidence, as a data break is routed to the owner of its source, and tracks it until it is closed. The owner decides the
cause; an outside cause is never a reason not to measure or escalate.

A boundary divides decisions, not data or computation. The functions on either side work on the same unified system and
read the same shared record under their own entitlements; what the table assigns is who decides, as [decision
rights](09-decision-rights.md#who-decides-what) sets out.

## The three pillars
The pillars overlap in data but not in question, and market and performance risk are divided by time.

| | Market risk | Liquidity risk | Performance risk |
|---|---|---|---|
| **How the mandate fails** | The portfolio takes more or less risk than the mandate intends | The portfolio cannot meet a call on its cash in time and at a fair cost | The portfolio does not deliver what was promised, in the way it was promised |
| **Lens** | What could happen, from today's holdings, absolute and relative | Calls on cash against what the portfolio can raise | What did happen, and whether the promise is kept |
| **Stages served** | Construct, before a trade; Oversee, every day | Construct, before a trade; Oversee, every day | Oversee, every day; Assess, after a period |
| **Data it rests on** | Holdings, market prices and factor exposures | Holdings, market depth and trading cost, dealing terms and investor flows | Returns, the benchmark or objective, and the holdings and exposures behind them |
| **Covers** | Value at risk, expected shortfall and volatility; ex-ante tracking error and the risk budget; sensitivities; concentration; stress, reverse stress and the drawdown headroom they leave; pre-trade what-ifs; leverage; counterparty exposure | Time and cost to sell, leaving out encumbered assets; every call on cash the vehicle faces; redemption coverage; readiness of liquidity management tools; stale and unpriceable holdings | Outcome against benchmark, peers or objective; ex-post tracking error and realised drawdown; attribution, including the split of return into [beta and alpha](01-return.md); active share and style drift; risk-adjusted returns |
| **Typical triggers** | A breach or an alert; a large move | Falling coverage; a large redemption or margin call | Material underperformance |
| **Main audience** | Risk managers and investment teams | Risk managers, fund boards | Investment teams, investment oversight |

Two rules keep the pillars apart.

- **Each measure has one owner.** A measure that serves two pillars, such as concentration, which drives both potential
  loss and the cost of selling, is computed once and read by both.
- **Each forecast has a realised counterpart.** Ex-ante tracking error is tested against ex-post, value at risk against
  realised losses, and the drawdown performance risk measures sets the headroom market risk reads under stress.

## Sources
- Financial Stability Board (2023). *Revised Policy Recommendations to Address Structural Vulnerabilities from Liquidity
  Mismatch in Open-Ended Funds.* Liquidity matched to dealing terms as part of what an open-ended fund promises.
- International Organization of Securities Commissions (2025). *Revised Recommendations for Liquidity Risk Management
  for Collective Investment Schemes.* Both sides of the liquidity balance, and the tools for managing it.
