# Market risk

## The essentials
**Market risk** asks whether a portfolio carries the risk its mandate intends, within the range it allows, and how much
it could lose.

**Construct, before a trade:** on the unified system, everyone sees the same numbers, and the logic behind them is an
open book. A what-if, whoever runs it, shows what a proposed trade adds to risk, to the budget and to time to sell. The
portfolio manager then makes a risk-informed call, taking on only intended risk.

**Oversee, every day:** the analytics engine measures every portfolio and, because every loss estimate is a model, runs
it through the scenarios that would break its mandate, then triages what needs attention. The AI investigates each item
and drafts an explanation. The risk manager prioritises, judges what matters and challenges the portfolio manager where
it does, on the same items both read in the [shared
record](../framework/05-principles.md#7-hand-over-judgement-not-documents).

**Where it connects:** the pillar's forward-looking measures have realised counterparts in [performance
risk](performance-risk.md), and its signals feed [liquidity risk](liquidity-risk.md) and the [integrated
view](integrated-view.md).

## Workflows in this pillar

| Workflow | Cadence | Output | Used by | For which decision |
|---|---|---|---|---|
| Daily monitoring and exceptions | Daily | Triaged queue, explained | Risk manager | What to escalate or query |
| Risk budget review | Daily use; monthly review | Budget use against realised return, by bet | Risk manager | Which bets to challenge |
| Risk committee review | Monthly | Each portfolio's risk profile in the shared record; a decision paper | Risk committee | Whether each profile fits its mandate |
| Stress and scenario testing | Daily run; library reviewed monthly and on events | Stress losses by portfolio | Risk committee | Whether each mandate can bear the losses |
| Pre-trade what-ifs | On request | What a proposed trade adds to risk and to time to sell | Investment team, risk manager | Whether and how much to trade |
| Counterparty exposure monitoring | Daily | Exposure against limits | Risk manager | Whether to reduce exposure |
| New instrument review | On request | How it is measured | Risk manager, investment team | Whether it can be held |
| Ad hoc queries | On request | Answers on exposures and risk | Investment team, risk manager | Positioning decisions |
| Firm's footprint | Daily | Holdings totalled across portfolios by issuer, counterparty and factor, which do not net | Integrated view | Where the firm is crowded |

"Daily" is the analytics engine's run. How often and how deeply a person reviews a portfolio follows its [materiality
tier](../framework/09-decision-rights.md#the-size-of-the-function).

Daily monitoring is the flagship: it runs most often, and most of the other workflows draw on what it computes. It
runs in eight steps:

| # | Step | Owner |
|---|---|---|
| 1 | Load data, compute every measure, compare to limits and the previous day | Analytics engine |
| 2 | Decompose each change by position and risk factor | Analytics engine |
| 3 | Triage by materiality; run the analyses set for each item's rule | Analytics engine |
| 4 | Follow up where the findings point further; draft an explanation | AI |
| 5 | Grounding check on every draft | Analytics engine |
| 6 | Prioritise the queue, edit explanations, decide what matters; sign off what is published to the shared record | Risk manager |
| 7 | Draft the question to the portfolio manager, linked to its item in the shared record | AI |
| 8 | Edit and send the question; confirm the judgement on record | Risk manager |

The portfolio manager reads each signed-off item on their portfolios in the shared record, with a question where the
risk manager has one.

- **Risk budget review.** Allots ex-ante tracking error to the portfolio's bets and reads what each bet uses against the
  return it has earned, which performance risk measures. The budget carries no limit of its own: the daily check is of
  ex-ante tracking error against its range. Each month, a bet that uses a large share of the budget is tested on its
  cumulative return against the risk it has used, and a bet whose return is
  [significantly](performance-risk.md#windows-and-significance) below zero is challenged: the portfolio manager resizes
  it, cuts it or explains why it stays.
- **Risk committee review.** The committee reads the month's exceptions and their resolution in the shared record, and
  receives a decision paper for what it must decide, as in the [redesign method's worked
  example](../framework/07-redesign-method.md#worked-example-a-monthly-risk-and-performance-report).
- **Stress and scenario testing.** Runs every scenario in the library against every portfolio, daily; how the library is
  built and governed is under [stress and reverse stress](market-risk.md#stress-and-reverse-stress).
- **Pre-trade what-ifs.** Whoever needs them runs them in the investigate mode, on the same governed analyses: the
  analytics engine runs the daily calculations on a proposed trade and computes what it adds to VaR, concentration,
  tracking error and budget use, and, from [liquidity risk](liquidity-risk.md#workflows-in-this-pillar)'s measures, to
  time to sell and redemption coverage. Everyone sees the same figures, and anyone can trace each one to the rule and
  the data that made it, so the discussion is about the trade, not about whose numbers are right. The risk function owns
  the analysis and the portfolio manager makes the call, as [decision
  rights](../framework/09-decision-rights.md#self-service-and-challenge) sets out.
- **Counterparty exposure monitoring.** Runs inside the daily process, with its own limits. Approving which
  counterparties may be used stays with the function that owns that decision.
- **New instrument review.** Before an existing portfolio holds a new kind of instrument, the analytics engine checks
  that it can be priced, classified and measured, or has a proxy under the [proxy
  policy](../framework/03-data-integrity.md#proxies), and the risk manager decides whether it can be held.
- **Ad hoc queries.** They become investigations: someone asks in plain words, and the AI runs the drill-down, the
  aggregation or the what-if through the analytics engine and reports the figures with the runs behind them, as set out
  in [working with AI](../framework/06-working-with-ai.md#three-modes-of-working).
- **The firm's footprint.** The daily run totals holdings across portfolios by issuer, counterparty and factor for the
  [firm's footprint](integrated-view.md#the-firms-footprint). These totals do not net.

## Materiality and exceptions
A **breach** is a reading beyond a hard limit, and an **alert** a reading beyond an internal limit. An **exception** is
any reading the rules flag for attention today: a breach, an alert or, within the limits, a move or level worth
investigating, such as a sudden one-day rise in VaR. A **watch item** is a reading beyond an early warning, or a pattern
worth watching, such as a reading near its limit for several days. Every portfolio is checked in full against every
rule.

The queue comes from a small number of kinds of rule, each owned and versioned as a [governed
parameter](../framework/08-controls.md#governed-parameters). **The example values below are illustrative and are not
recommendations;** each risk function sets its own.

| Kind of rule | Example (illustrative) | What it catches | What it gives |
|---|---|---|---|
| Level against limit | VaR above its limit, or above an early warning such as 90% of it | Breaches, alerts and near-limit readings | Exception on a breach or an alert; watch item above the early warning |
| Change since the previous day | Any measure with a limit, such as VaR, moving by more than a set share in one day; each measure has its own threshold | Sudden shifts in risk | Exception |
| Against the portfolio's own history | A measure, such as volatility, outside its usual range | Unusual risk for this portfolio | Exception |
| Headroom against drawdown tolerance | A stress loss larger than the headroom left before the drawdown tolerance, absolute or relative, or above an early warning of it | Mandates nearing the loss that would end them | Exception beyond the headroom; watch item above the early warning |
| Ex-ante tracking error | Outside the range the mandate terms imply, or beyond an early warning of it | Too much or too little active risk | Exception outside the range; watch item beyond the early warning |
| Persistence | A near-limit reading for several consecutive days | Slow drift towards a limit | Watch item |
| Concentration | One issuer or sector above the risk function's early warning, set below the mandate's limit | Build-up of single-name risk | Watch item |
| Jump to default | The loss if one issuer defaulted, net of expected recovery, above an early warning | Single-name credit loss | Watch item |
| Rating floor | A holding within one notch of the mandate's rating floor, read with its time to sell | A downgrade that would force a sale | Watch item |
| Leverage | Gross or net exposure above its internal limit, or above an early warning of it | Scale or risk beyond what the mandate intends | Exception above the limit; watch item above the early warning |
| Counterparty exposure | Exposure to one counterparty, net of collateral and with the add-on, above a share of its limit | Concentrated counterparty risk | Watch item; exception on a breach or an alert |
| Risk budget | A bet using a large share of the budget whose cumulative return is significantly below zero for the risk it used | Risk that may not be earning its place | Exception; a run of periods without return is a watch item |

**Hard limits.** A breach of a position or eligibility rule is routed to compliance, while the risk function's own early
warning below it stays in the queue. A breach of a risk-measured hard limit enters the queue as an exception and is
reported to compliance the same day, as [limits and escalation](../framework/04-limits-and-escalation.md) sets out.

**Internal limits.** An alert follows the [breach and alert
lifecycle](../framework/04-limits-and-escalation.md#the-breach-and-alert-lifecycle): the AI may send a notice a governed
rule covers, and the risk manager reviews it the same day.

**Triage.** Breaches come first, then alerts, then the other exceptions, then watch items, those beyond an early warning
before persistence. Within a tier, items are ordered by size relative to the threshold, and a portfolio with several
items comes above a portfolio with one. The triage rule is itself a governed parameter, because it decides what the risk
manager reads first; what to act on first is then the risk manager's call.

**Shared with performance risk.** Ex-ante tracking error and risk budget exceptions also go into the next challenge pack
in [performance risk](performance-risk.md), where the portfolio manager answers them.

## What the AI drafts
Every number in the draft appears in the facts beside it, so the [grounding
check](../framework/08-controls.md#the-grounding-check) would pass. Fund A is an exception, for its large one-day rise,
and also a watch item, for being above its early warning. Besides the decomposition, the analytics engine ran the two
analyses set for a VaR exception, and the AI chose one follow-up. **The fund and figures are illustrative.**

| Fact | Value |
|---|---|
| Fund | Fund A |
| Measure | 1-day 99% VaR |
| Today / previous day | 2.31% / 1.84% |
| Change | +0.47 percentage points |
| Limit / utilisation | 2.50% / 92% |
| Largest contributor (position) | Technology equity basket, +0.29 points |
| Second contributor (position) | Energy equity basket, +0.12 points |
| The technology basket in other portfolios (run 1) | Above 0.20 points of VaR in 3 of 40 portfolios |
| Tilts on record for Fund A (run 2) | A technology overweight, recorded from the investment committee's minutes |
| The technology basket's contribution, by source (run 3, the AI's follow-up) | Larger position +0.21 points; higher volatility +0.08 points |

> Fund A's 1-day 99% VaR rose from 1.84% to 2.31%, which is 92% of its 2.50% limit. Most of the 0.47 percentage point
> rise came from the technology equity basket (0.29 points), with a further 0.12 points from the energy equity basket.
> The technology basket adds more than 0.20 points of VaR in 3 of 40 portfolios (run 1), and Fund A's technology
> overweight is a tilt on record (run 2). Of the basket's 0.29 points, 0.21 came from a larger position (run 3).

## Design choices
A risk function chooses how each of its measures is computed, whether in software it buys or builds in-house, records
the choice and tests it. Independent validation of the models sits outside the risk function, as set out in [investment
risk](../framework/02-investment-risk.md#scope-and-boundaries).

### Value at risk and expected shortfall
| Choice | Options | Trade-off |
|---|---|---|
| Method | Historical simulation, parametric, Monte Carlo | Historical keeps the shape of past moves but only those moves; parametric is fast and smooth but thin in the tail; Monte Carlo is flexible but rests on the model behind it |
| Confidence and horizon | For example 99% over one day for value at risk, or 97.5% for expected shortfall | Higher confidence says more about the tail and is noisier; a longer horizon needs scaling or overlapping periods |
| Lookback and weighting | A short window, a long window, a long window with gradual decay | A short window reacts fast and jitters; a long window is stable and slow; decay sits between |
| Expected shortfall | Alongside value at risk, or instead of it | Sees the tail beyond the threshold, but needs more data to estimate |
| Stressed period | A separate measure on a fixed period of stress | Keeps a stressed view when the recent window is calm |

**Illustrative setup** (not a recommendation): historical simulation; 1-day 99% value at risk alongside 97.5% expected
shortfall; a long window with gradual decay, the same as the betas use, so the measure moves when markets or positions
move rather than when an old day drops out (belief 7); and a separate value at risk on a fixed stressed period.

### Factors
The risk function chooses the factor model behind ex-ante tracking error and the risk decomposition, and the analytics
engine runs it. Tracking error is divided among factors and positions under a named convention, such as Euler
allocation, so that the shares sum to the whole; anything that does not reconcile is shown, not absorbed. Its factors
are the [declared factor list](alpha-and-beta-method.md) of the alpha and beta method, or map to it, many to one where
needed, and carry the same generator tags. Risk by factor and return by factor then line up, so the risk budget review
can set what each bet uses beside what it earns, and one set of factors explains any period's return and change in risk
([connection](../framework/00-philosophy.md#3-connection)).

**Exposures are computed once** in the daily run, for this pillar and for the [alpha and beta
method](alpha-and-beta-method.md#computing-the-split). A direct measure is used where one exists: duration for rates,
duration times spread for credit and the currency weight for currency, each scaled against its basket, so that a bond
with a duration of 6 against a basket of 4 has an exposure of 1.5. Equity market and style exposures are betas,
estimated together against all the baskets so that overlapping baskets do not count the same return twice, over a long
window with gradual decay ([belief 7](../framework/00-philosophy.md#beliefs)). A security with little history uses a
proxy under the [proxy policy](../framework/03-data-integrity.md#proxies), such as its sector's beta. (The figures are
illustrative.)

### Backtesting
A backtest is judged against what the chosen design implies, stated before the test. An **exceedance** is a day whose
loss is larger than value at risk.

- **A long lookback is built to be stable,** so exceedances cluster when conditions change. Clustering is expected and
  recorded, and does not by itself lead to recalibration. The judgement is the count of exceedances over a long period
  against the number expected, read in zones set in advance, for example green, amber and red.
- **A short, responsive measure is built to adapt,** so for it clustered exceedances are a failure, and the backtest
  adds a check that exceedances are independent of each other.
- **Expected shortfall** is checked against the average of the losses beyond value at risk.

A stable measure is paired with a responsive one (belief 7). Value at risk on the long window carries the limits;
volatility on a short window is the early sign that conditions are changing, through the rule on readings outside the
portfolio's usual range.

### Stress and reverse stress
- **The library** holds historical episodes, hypothetical scenarios and sensitivity shocks to single factors, and is
  reviewed on a set cycle and when [the regime
  changes](../framework/04-limits-and-escalation.md#how-internal-limits-are-calibrated).
- **The library covers how each return generator fails.** The [how return is
  earned](../framework/01-return.md#how-does-each-generator-fail) chapter names three ways: a drawdown in market risk
  premia, a crowded reversal in a style premium, and books built on selection skill losing together. The review of the
  library checks that each has at least one scenario.
- **A scenario becomes shocks to every factor** in two steps: shocks are set on the factors that drive the scenario, and
  the other factors are filled in from how they moved with those factors in the past.
- **Proposals** for new scenarios come from what the risk function holds: the portfolio's and the firm's exposures,
  the gaps in the library against how each return generator fails, and events that have reached the data or the
  documents store. The AI proposes the story and never the size. A proposal is a story to calibrate, never evidence
  that the event is under way.
- **Shock sizes** come from data, where the analytics engine computes them from a historical episode, or from the risk
  manager.
- **Reverse stress** works back from the loss that would break the mandate: the analytics engine searches for the
  smallest combination of shocks that would cause it, and the risk manager judges how plausible that combination is.

### Credit: default and migration
- **Default.** **Jump to default** is the position times one minus the expected recovery rate, which is a governed
  parameter. It is read as a concentration measure, with an early warning, because one default in a concentrated or
  high-yield portfolio can cost far more than spread volatility suggests.
- **Migration.** A downgrade shows up as wider spreads, so spread stress covers it. One event is not covered that way: a
  downgrade below a mandate's rating floor forces a sale, at a cost that depends on how long the holding takes to sell.
  An early warning therefore flags holdings close to the floor, read with their [time to
  sell](liquidity-risk.md#time-and-cost-to-sell).

### Leverage and options
Leverage is measured two ways, each with an internal limit: **gross exposure**, the sum of all positions without
netting, which shows scale; and **net exposure**, what is left after netting and hedging, which shows the risk actually
taken. Derivatives are converted to the equivalent position in the underlying before either is summed: an option by its
delta, and an interest rate derivative by its duration against a common maturity.

Options are measured by delta, gamma and vega in the daily run, and revalued in full under stress.

### Counterparty exposure
Exposure to a counterparty is the current exposure net of the collateral held under netting agreements, plus an add-on
for how far it could grow before the next collateral call. It includes the counterparties to share-class hedges and the
borrowers of lent securities, net of the collateral they have posted. The internal limit applies to the total.

### Where the measures are weak
| Measure | Where it is weak, and which way it errs | How the function tests it |
|---|---|---|
| VaR and expected shortfall | Regime changes and losses beyond the tail; after a calm period it understates risk | Backtesting judged against the design, as above |
| Ex-ante tracking error | Model and factor choice; when correlations rise in stress it understates active risk | Comparison with ex-post tracking error from performance risk |
| Sensitivities | Large moves and non-linear positions; a linear reading understates losses on short options and overstates them on long ones | Comparison with full revaluation |
| Estimated betas | Estimation noise and short histories; they err either way, more for securities with little history | Comparison with a regression on portfolio returns |
| Jump to default | The recovery rate assumed; recoveries fall when defaults come in waves, so it understates the loss then | Comparison with recoveries in past defaults |
| Risk budget review | Return over a window holds luck, so a sound bet can look poor and a weak one sound; it errs either way | Significance over longer windows |
| Stress tests | Scenarios nobody thought of; the library can only understate | Review of the library against current conditions; the integrated view's [read of portfolios with no exception](integrated-view.md#limits-of-the-view) |
| Scenario fill-in | Correlations rise in stress, so factors filled in from calmer co-movement understate joint losses | Comparison with co-movement in past stressed periods |
| All measures | Thinly traded or stale-priced holdings understate volatility and exposure | Flags from [liquidity risk](liquidity-risk.md) |
| AI explanations | Weight on the wrong driver, even when every number is correct | How often and how much risk managers edit the drafts; a sample reviewed against the full decomposition; seeded drafts with a wrong driver |

## Controls and measures specific to this pillar
The general [controls](../framework/08-controls.md) apply in full. This pillar adds two.

- **Decomposition reconciles before drafting.** The contributions by position and by factor must add up to the total
  change, within a stated tolerance, before the AI drafts from them. A decomposition that does not reconcile is an
  exception in its own right.
- **The scenario library is governed.** Scenarios the AI proposes are recorded as proposals; the risk manager's
  calibration and approval are recorded before a scenario enters the library.

Of the [four dimensions](../framework/07-redesign-method.md#four-dimensions) a redesigned workflow is measured on, speed
and capacity matter most here.

| Dimension | Measure for this pillar |
|---|---|
| Speed | Time from data availability to the first signed-off item a portfolio manager can read |
| Capacity | Portfolios reviewed in depth per day |
| Quality | Issues found late, for example a breach or an alert first noticed by someone else |
| Influence | Issues raised with portfolio managers and actions taken |
| Pillar-specific | Share of drafts that needed substantive edits; backtesting exceedances within expectation |

## Sources
- Basel Committee on Banking Supervision (1996). *Supervisory Framework for the Use of "Backtesting" in Conjunction with
  the Internal Models Approach to Market Risk Capital Requirements.* The green, amber and red zones for reading a count
  of exceedances.
- International Organization of Securities Commissions (2019). *Recommendations for a Framework Assessing Leverage in
  Investment Funds.* Gross and net exposure, with derivatives converted to the equivalent position in the underlying.
- Jorion, P. (2006). *Value at Risk: The New Benchmark for Managing Financial Risk*, 3rd edition. McGraw-Hill. Value at
  risk, expected shortfall, stress testing and backtesting.
- Litterman, R. (1996). Hot Spots and Hedges. *Journal of Portfolio Management*, special issue. Decomposing a change in
  risk by position and factor, and marginal risk for what-ifs.
- Grinold, R. and Kahn, R. (2000). *Active Portfolio Management*, 2nd edition. McGraw-Hill. Ex-ante tracking error and
  allotting active risk to bets.
- Kupiec, P. (1995). Techniques for Verifying the Accuracy of Risk Measurement Models. *Journal of Derivatives*.
  Counting value at risk exceedances against the number expected.
- Christoffersen, P. (1998). Evaluating Interval Forecasts. *International Economic Review*. Testing whether exceedances
  are independent of each other as well as correct in number.
- Acerbi, C. and Tasche, D. (2002). On the Coherence of Expected Shortfall. *Journal of Banking and Finance*. Expected
  shortfall as the average loss beyond the threshold.
- Breuer, T., Jandacka, M., Rheinberger, K. and Summer, M. (2009). How to Find Plausible, Severe and Useful Stress
  Scenarios. *International Journal of Central Banking*. Searching for the scenarios that break a portfolio, and judging
  their plausibility.
