# Limits and escalation

## The essentials
**Limits and escalation** asks which limits apply to a portfolio, who owns each, and what happens when a reading goes
beyond one.

A mandate allows a range of risk, and a portfolio may sit anywhere inside it. Limits and early warnings mark the edges
of that range, so that the portfolio manager, the risk manager and investment oversight know where each portfolio
stands. Hard limits, from the mandate or regulation, must be rectified, and compliance owns their legal reading; a
reading beyond one is a **breach**. Internal limits are soft: the risk function sets them where the mandate is silent,
to produce insight first; a reading beyond one is an **alert**. Early warnings sit ahead of both, and a reading beyond
one is a watch item, neither a breach nor an alert.

Each day the analytics engine detects a breach or an alert, checks whether a recorded data break explains it and
classifies it as active or passive. The AI explains the findings and drafts the notice, and the risk manager reviews,
challenges and confirms them. The AI then tests the portfolio manager's explanation against the data. For an
alert, the portfolio manager rectifies it by its deadline or proposes a new timeline, citing the need, and the head of
risk decides the proposal.

Escalation has an end: where the portfolio manager disagrees with the head of risk's decision on a timeline, the risk
committee decides and its decision binds. What it cannot resolve goes to the board's risk or audit committee, the last
resort, and the executive committee is told.

## Where limits come from
Limits come in three layers, and the first has two kinds.

| Layer | What it is | Who owns it |
|---|---|---|
| Mandate and regulatory limits: position and eligibility rules | Limits written in the portfolio's governing documents or in regulation on what may be held and how much of it, such as a maximum weight in one issuer | Compliance |
| Mandate and regulatory limits: risk-measured limits | Limits written in the governing documents or in regulation on a measure that only the analytics engine computes: leverage, exposure measured by value at risk, counterparty exposure and liquidity | The risk function monitors them; compliance owns the legal reading and the breach report |
| Internal limits | Limits the risk function sets where the mandate is silent, such as an absolute risk limit for a benchmarked portfolio | The risk function |
| Early warnings | Levels set ahead of a limit of either kind, so that a reading is seen before it crosses the limit, or on a measure that has no limit | The risk function |

**Hard limits must be rectified.** Compliance's reading of the governing term governs every hard limit, and its coded
rule implements that reading. Where the risk function's [mandate terms](../pillars/performance-risk.md#mandate-terms)
hold the same limit, they are reconciled to compliance's reading, and a difference is routed to compliance; until it
rules, the governing term stands.

**Position and eligibility rules:** the risk function shows each one beside its own readings, sets its own early
warnings ahead of them, and routes any breach it sees to compliance.

**Risk-measured limits** are the risk function's own duty, because only the analytics engine can compute them. It
detects and verifies a breach, tells compliance and the portfolio manager on the same day, and tracks the rectification.

**Internal limits are soft limits.** They are [governed parameters](08-controls.md#governed-parameters), owned by the
risk function, and they cover what the mandate leaves unsaid. A mandate that sets a benchmark and a tracking error
budget rarely says how much the portfolio may lose in total; an internal limit on value at risk says it for the risk
function. Each internal limit is set for its portfolio, from what the mandate intends, not copied from a firm-wide
number; a limit set for a strategy may serve as the default for its portfolios, with each portfolio's override recorded.
For a new portfolio, internal limits are first set in the [new portfolio review](../pillars/new-portfolio-review.md),
with the head of risk's approval.

**Early warnings sit ahead of every limit,** hard or soft, on the side a reading approaches from: below a ceiling and
above a floor. A measure with no limit can carry an early warning of its own. A reading beyond an early warning is a
watch item, neither a breach nor an alert.

## What internal limits are for
Internal limits exist first to produce insight: they keep the portfolio manager, the risk manager and investment
oversight on top of an issue, start the conversation and record its outcome. They are designed so that they can
constrain when needed, but whether to use them that way is a judgement, not an automatic ruling. Automatic constraint is
what hard limits are for.

By default, a risk function sets internal limits on:

| Measure | What the limit covers | Pillar |
|---|---|---|
| Value at risk or expected shortfall | Absolute forward-looking risk | [Market risk](../pillars/market-risk.md) |
| Ex-ante tracking error | A range, so that active risk is neither too high nor too low for the mandate | [Market risk](../pillars/market-risk.md) |
| Leverage, as gross and net exposure | The scale of positions, and the exposure left after netting and hedging | [Market risk](../pillars/market-risk.md) |
| Counterparty exposure | Exposure to each firm the portfolio trades with, lends securities to or holds assets through | [Market risk](../pillars/market-risk.md) |
| Redemption coverage | Unencumbered liquid assets against the stressed calls on cash, at the horizon the dealing terms set | [Liquidity risk](../pillars/liquidity-risk.md) |

Where the governing documents or regulation already set a limit on one of these measures, that limit is a risk-measured
hard limit, and the internal limit sits inside it. A firm adds internal limits on other measures where its mandates
call for them.

Other readings, such as stress losses against the drawdown tolerance, concentration below a mandate limit, flows and
relative return, are watched through early warnings and the pillars' rules rather than limits.

## How internal limits are calibrated
A risk function chooses how to calibrate each internal limit, and records the choice. The approaches differ in what they
anchor to.

| Approach | What it anchors to | Strength | Weakness |
|---|---|---|---|
| From the mandate | The tracking error budget, the risk of the benchmark, the loss the mandate can bear | Follows what the client intended (belief 1) | Many mandates say little about absolute risk, so the anchor is partly judgement |
| From the portfolio's history | The risk the portfolio has run over a long window, plus a buffer | Simple and specific to the portfolio | Builds in whatever risk the portfolio already ran, intended or not |
| From comparable portfolios | The risk run by portfolios with the same strategy | Shows when a portfolio is out of line with its peers | Peers can share the same unintended risk |
| From stress | The loss under stress that would break the mandate, worked back to a limit | Ties the limit to the tail and the path (belief 4) | Rests on the scenarios being plausible |

Whatever the approach, a limit is tested by how it behaves. A limit that is never approached says nothing, and one that
is exceeded all the time is ignored; both are reviewed on the cycle set out in
[controls](08-controls.md#governed-parameters). A limit is also reviewed when the regime changes: a move in volatility,
correlation or liquidity beyond a set level, or a failed backtest of the responsive measure, triggers a review of the
internal limits, early warnings, scenario library and stress adjustments. The levels are governed parameters, and any
change is approved as at any other time, weighing the cost of selling. The review may find that nothing changes, and
records that. Hard limits and the mandate's tolerance do not move with the market.

## The breach and alert lifecycle
The lifecycle below runs for a breach and for an alert. A breach of a risk-measured hard limit follows the same stages,
except that the decision is always to rectify, compliance writes the breach report and any extension is compliance's.
A breach of a position or eligibility rule follows compliance's process. Where a regulation classifies a breach in its
own terms, compliance reads them.

| # | Stage | What happens |
|---|---|---|
| 1 | Detect | The analytics engine finds the breach or alert in the daily run |
| 2 | Verify | The analytics engine checks the reading against recorded [data breaks](03-data-integrity.md#quality-before-computation): is it real? A breach or alert it matches to a break is marked data-affected, not closed, and the owner of the source is told; once the corrected data is rerun, it closes if the reading was false and continues if it stands. The risk manager reviews each mark the same day and confirms every other breach or alert |
| 3 | Classify | Active, caused by a trade or decision, or passive, caused by market moves, flows or corporate actions; the analytics engine classifies from the trade records and the risk manager confirms |
| 4 | Notify | The portfolio manager, investment oversight and the head of risk are told, with the facts; where the engine finds a governed rule covers the notice, the AI sends it, and the risk manager reviews it the same day |
| 5 | Explain | The portfolio manager explains the position, and the explanation is recorded; the AI tests it against the data and reports what supports it and what contradicts it |
| 6 | Decide | A breach is always rectified. For an alert, the portfolio manager decides: rectify it by its deadline, or propose a new timeline, citing the need; the head of risk decides the proposal, and a refusal leaves the deadline in place; where the portfolio manager disagrees with a refusal, the risk committee decides |
| 7 | Rectify | The reading returns within the limit by its deadline, or by the new timeline the head of risk approved |
| 8 | Close | The outcome is recorded, with the reason, the breach or alert is closed and the head of risk is told |

Who does each step:

| # | Step | Owner |
|---|---|---|
| 1 | Detect the breach or alert; check it against recorded data breaks; classify it as active or passive; decide whether a governed rule covers its notice | Analytics engine |
| 2 | Explain what the checks found; mark a breach or alert the engine matched to a data break as data-affected, and draft the notice to the owner of its source; draft the notice to the portfolio manager, investment oversight and the head of risk, and send it, once the grounding check in step 3 passes, where the engine found the rule covers it | AI |
| 3 | Grounding check on the notice | Analytics engine |
| 4 | Confirm the breach or alert and its classification; send a notice the rule does not cover; review the same day what the AI sent or marked | Risk manager |
| 5 | Record the portfolio manager's explanation | Analytics engine |
| 6 | Test the portfolio manager's explanation against the data; draft the decision note with what supports and what contradicts it, citing how similar breaches were decided | AI |
| 7 | For an alert, decide: rectify, or propose a new timeline | Portfolio manager |
| 8 | Decide a proposed new timeline | Head of risk |
| 9 | Decide where the portfolio manager disagrees with a refusal | Risk committee |
| 10 | Track the rectification to its deadline; escalate a missed deadline; rerun a data-affected breach or alert on the corrected data | Analytics engine |
| 11 | Confirm the close and report it to the head of risk; the record goes to the risk committee | Risk manager |

**Investment oversight**, told at the Notify stage, is the head of investments, or the committee that supervises the
portfolio managers on the firm's behalf.

**Active and passive differ.** An active breach or alert comes from a choice, so the question is why it was made and
whether it should stand. A passive one comes from markets or flows, so the question is whether the position still fits
the mandate now that conditions have changed; a passive reading that a trade then deepens is classified active from
that day. Deadlines differ accordingly, and are set in advance: for example, an active alert is decided within a day and
a passive alert within a set number of business days. (The examples are illustrative.) Where regulation defines which
breaches are active or passive, or sets a deadline for reporting one, that definition and deadline govern, as
compliance reads them.

**A new timeline is a decision, not a lapse.** A timeline the head of risk approves for an alert is recorded with the
portfolio manager's reason, the decision and the new deadline. The alert stays reported until it is rectified, and a
missed new deadline escalates. Repeated requests are a sign that the limit needs recalibrating, not that it should be
ignored.

## Escalation
Escalation follows a stated path. **The deadlines are illustrative.**

| Trigger | From | To | Deadline | What the body can decide |
|---|---|---|---|---|
| A rectification passes its deadline | Analytics engine | Head of risk | The same day | Require the rectification or, for an alert, extend the deadline once, with a reason |
| A decision on an alert passes its deadline | Analytics engine | Head of risk | The same day | Require the rectification, or take it to the risk committee |
| The portfolio manager disagrees with the head of risk's refusal of a new timeline for an alert | Portfolio manager | Risk committee | Its next meeting, or one called within 5 business days | Require rectification by a date, approve the new timeline, or change the limit |
| The risk committee cannot resolve a breach or an alert, or its decision is not followed | The risk committee's chair | The board's risk or audit committee, or the board where it has neither; the executive committee is told | Its next meeting, or one called sooner | Direct the outcome; it is the last resort |
| A member of the risk committee dissents from its decision | The member | The board's risk or audit committee, or the board | Its next report | Ask the committee to review its decision; the decision stands until then |
| A breach of a hard limit | Risk function | Compliance | The same day | Under compliance's process |
| Product governance proceeds against the risk function's opinion on a new portfolio | Head of risk | Risk committee | Its next meeting | Require conditions, or record the dissent for the board |
| A watch list portfolio that investment oversight escalates | Investment oversight | Risk committee | Its next meeting | Require an action by a date, or keep the portfolio under watch |
| A portfolio the risk function judges unresolved | Head of risk | Risk committee | Its next meeting | Require an action by a date, or keep the portfolio under watch |

**The risk committee decides a disputed alert and an escalated watch list portfolio,** and its decision binds the
portfolio manager. It is a committee of the executive committee, with authority delegated over risk
decisions; it is chaired by someone independent of the investment teams, and includes the head of risk and the head of
investments. What it cannot resolve goes past the executive committee to the board's risk or audit committee, so that a
contested risk decision is not settled by the heads whose business it concerns. The head of risk puts the risk
function's view there, and the executive committee is told.

**The board sees the outcomes.** On its reporting cycle, the board receives the breaches of hard limits, the alerts
under a new timeline and their deadlines, the committee's binding decisions and any dissent. What the client of a
segregated mandate is told follows the mandate's reporting terms and compliance's process.

## Who approves what
The head of risk decides operational calls; the risk committee decides the framework and steps in on a dispute.

| Decision | Who approves | Record |
|---|---|---|
| Acknowledging a reading beyond an early warning | Risk manager | The reading, the reason it stands and when it will be looked at again |
| How an alert is handled: rectify by its deadline, or propose a new timeline | Portfolio manager | The decision note, with the reason |
| A new timeline for an alert | Head of risk | The alert, the reason, the new deadline and any conditions; the alert stays reported until it is rectified |
| A refusal of a new timeline that the portfolio manager disputes | Risk committee | The decision note, with the reason |
| Setting a new portfolio's first internal limits | Head of risk, on the risk manager's proposal | The limits, how each was calibrated and the reason |
| Setting a drawdown tolerance the governing documents do not state | Head of risk, on the risk manager's proposal | The tolerance, what the mandate intends and the reason |
| Allowing an action to run under a governed rule without sign-off beforehand | Head of risk | The rule, the evidence that it passed the four tests and the date it takes effect |
| Changing an internal limit or how it is calibrated | Head of risk | The old and new values, the reason and the date it takes effect |
| The legal reading of a hard limit, its breach report and any extension | Compliance, under its own process | Routed or reported by the risk function, with the evidence |

## What the AI drafts
Every number in the draft appears in the facts beside it, so the [grounding check](08-controls.md#the-grounding-check)
would pass. **The fund and figures are illustrative.** Fund P has an alert on an internal limit, so it is also an
exception.

| Fact | Value |
|---|---|
| Fund | Fund P |
| Measure | 1-day 99% VaR, under an internal limit |
| Today / previous day | 2.62% / 2.41% |
| Limit | 2.50% |
| Trades on the previous day | None |
| Classification | Passive |
| Change by source (decomposition) | Market volatility +0.21 points; position changes none |
| Deadline for a decision on a passive alert | 5 business days |

> Fund P's 1-day 99% VaR is 2.62%, above its internal limit of 2.50%, up from 2.41% the previous day. The alert is
> passive: no trades were made, and the rise came from higher market volatility. A decision to rectify or propose a new
> timeline is due within 5 business days.

## Controls and measures specific to limits
The general [controls](08-controls.md) apply in full. Limits add six.

- **Every breach and alert is recorded.** Detection, verification, classification, notice, explanation, decision and
  close are kept in the audit trail, and a data-affected one keeps its original reading beside the corrected one.
- **What the AI sends or marks is reviewed.** The risk manager reviews every notice the AI sent and every breach it
  marked data-affected the same day, and a review that disagrees follows the path in [automated
  actions](08-controls.md#automated-actions).
- **A new timeline lapses.** An alert under a new timeline returns to the queue on its new deadline if it is not
  rectified.
- **A breach is never accepted.** It is always rectified, and compliance decides any extension; who routes, reports and
  tracks it is set out under [where limits come from](04-limits-and-escalation.md#where-limits-come-from).
- **Escalation has an end.** Every path in the escalation table finishes with a decision that binds; a dissent does not
  suspend it.
- **Limits are reviewed by their behaviour and by the regime.** A limit that is never approached, or is exceeded
  repeatedly, is reviewed, and so are the limits when the regime changes.

Of the [four dimensions](07-redesign-method.md#four-dimensions) a redesigned workflow is measured on, speed and
influence matter most here: how soon a breach or an alert is known and decided, and whether the decisions are made and
kept.

| Dimension | Measure for limits |
|---|---|
| Speed | Time from detection to notice; time from notice to decision |
| Capacity | Breaches and alerts handled with a full record |
| Quality | Breaches and alerts first noticed outside the risk function; decisions made after their deadline |
| Influence | Breaches and alerts rectified, or given a new timeline, by a recorded decision; limits recalibrated from the record |
| Limits specific | Share of internal limits that were never approached, or were exceeded repeatedly, in a year |

## Sources
- Financial Stability Board (2013). *Principles for an Effective Risk Appetite Framework.* Risk appetite expressed as
  limits, with roles, escalation and the link between appetite and the limits that apply it.
- International Organization of Securities Commissions (2019). *Recommendations for a Framework Assessing Leverage in
  Investment Funds.* Gross and net exposure as measures of leverage, with derivatives converted to the underlying.
- Committee of Sponsoring Organizations of the Treadway Commission (2017). *Enterprise Risk Management: Integrating with
  Strategy and Performance.* Appetite, tolerance and the review of limits as part of governing risk.
