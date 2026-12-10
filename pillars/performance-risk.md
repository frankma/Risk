# Performance risk

## The essentials
**Performance risk** asks whether a portfolio is delivering what was promised, in the way it was promised.

**Oversee, every day:** the analytics engine tracks every portfolio's realised return, risk and drawdown, tests its
exposures against the confirmed [mandate terms](performance-risk.md#mandate-terms) and triages what needs attention. The
AI investigates each item and drafts a daily brief, so the risk manager and the investment team see each day what drove
the return and where style drift or unintended bets are forming. The risk manager prioritises, and what matters goes
into the next review.

**Assess, after a period:** attribution splits each portfolio's return by decision, by factor and into beta and alpha,
and significance over several periods shows how far a result could be luck, and its size against the promise shows
whether it matters. The analytics engine triages the period's issues, and the AI investigates them and drafts a
challenge pack: questions for the portfolio manager, each linked to its evidence. The risk manager sets the agenda and
runs the review on evidence independent of the portfolio manager; the AI tests each explanation against the data, and
agreed actions are tracked until closed.

**Good result, wrong source:** a portfolio that beats its benchmark through an exposure its mandate does not describe
has delivered the excess return, but not in the way it was promised, and the success may not last.

**Where it connects:** [market risk](market-risk.md)'s tracking error and risk budget exceptions feed the challenge
pack, and its forecasts are tested against what is realised here; underperformance often comes before redemptions, which
[liquidity risk](liquidity-risk.md) and the [integrated view](integrated-view.md) read.

## Workflows in this pillar

| Workflow | Cadence | Output | Used by | For which decision |
|---|---|---|---|---|
| Portfolio manager review | Quarterly | Challenge pack, minutes, actions | Risk manager | What must be explained |
| Attribution reporting | Monthly | Return by decision, by factor and into beta and alpha | Risk manager | Whether returns come from intended sources |
| Daily brief | Daily | What drove the day's return; drift and unintended bets as they form | Risk manager, investment team | What to take into the next review |
| Realised risk and drawdown | Daily | Ex-post tracking error; drawdown, absolute and relative | Risk manager | Whether the portfolio runs beyond its promise |
| Peer comparison | Monthly | Position against peers | Investment oversight | Whether the outcome is competitive |
| Style and mandate consistency | Daily | Exposures against mandate terms | Risk manager | Whether the portfolio drifts |
| Watch list management | Monthly | Portfolios under watch, with actions | Investment oversight | Whether to escalate |

"Daily" is the analytics engine's run. How often and how deeply a person reviews a portfolio follows its [materiality
tier](../framework/09-decision-rights.md#the-size-of-the-function).

The portfolio manager review is the flagship: it is where the pillar's evidence meets the person who can act on it. The
other workflows feed it. It runs in ten steps:

| # | Step | Owner |
|---|---|---|
| 1 | Track realised return, ex-post tracking error, drawdown, active share, information ratio, factors and peer position | Analytics engine |
| 2 | Test exposures against the mandate terms; flag drift and unintended bets | Analytics engine |
| 3 | Triage the portfolio's issues, with market risk's tracking error and risk budget exceptions; run the analyses set for each issue's rule | Analytics engine |
| 4 | Follow up where the findings point further, with the record of earlier reviews; draft the challenge pack: issues and questions, linked to their evidence | AI |
| 5 | Grounding check on the pack | Analytics engine |
| 6 | Review and edit the pack; set the agenda; publish the pack's items to the shared record | Risk manager |
| 7 | Run the meeting on the risk function's agenda; note each explanation and agreed action | Risk manager |
| 8 | Test the explanations noted against the data; draft the minutes and the action log from the notes and the pack, with what supports and what contradicts each | AI |
| 9 | Edit and agree the minutes and actions | Risk manager |
| 10 | Track follow-ups; raise an overdue action as an exception, for the risk manager to add to the watch list | Analytics engine |

- **Attribution** splits return by decision (allocation and selection), by factor and, through the [alpha and beta
  method](alpha-and-beta-method.md), into [beta and alpha](../framework/01-return.md), and shows each beta line by the
  [return generator](../framework/01-return.md#what-generates-return) that paid it: market risk premia or style premia;
  alpha is read against selection skill, which shows only over a long horizon, as a return that repeats. The generator
  tells the risk manager [how
  the return could stop](../framework/01-return.md#how-does-each-generator-fail), which sets the question to put to the
  portfolio manager.
- **Daily brief.** The AI investigates each day's items through the analytics engine, in the prepare mode, and drafts
  what drove the return and where drift or an unintended bet is forming, with every figure from the day's run. The risk
  manager and the investment team read the same brief, and what the risk manager judges to matter goes into the next
  challenge pack.
- **The watch list** holds the portfolios whose issues have not been resolved. It is a single list for the firm, owned
  by the risk function, to which this pillar and the [integrated view](integrated-view.md) both add portfolios.
  Investment oversight uses it to decide escalation, and an escalated portfolio goes to the risk committee, as [limits
  and escalation](../framework/04-limits-and-escalation.md#escalation) sets out.
- **Challenge.** When a portfolio manager explains an issue, the AI tests the explanation against the risk function's
  data and reports what supports it and what contradicts it, in the challenge mode of [working with
  AI](../framework/06-working-with-ai.md#three-modes-of-working). The risk manager weighs that evidence; the AI does not
  judge the explanation.

## Mandate terms
Testing a portfolio against what it promised needs the promise in a form the analytics engine can test. The AI extracts
the portfolio's stated objective, benchmark, style, limits, drawdown tolerance and dealing terms from its documents into
structured terms, each linked to the passage it came from, including the provisions for each liquidity management tool.
The analytics engine checks them against a list of the terms each type of portfolio is expected to have, so that a term
the AI missed shows as a gap to resolve rather than as nothing to confirm. The risk manager confirms the terms. Where
the documents state no drawdown tolerance, the risk manager proposes one from what the mandate intends, the head of risk
approves it, and it is recorded as a term like any other. The analytics engine then tests holdings and exposures against
the confirmed terms and flags style drift and unintended bets. For a hard limit, compliance's reading of the governing
term governs: the extracted limit is reconciled to it, and a difference is routed to compliance, not settled by the risk
manager. The risk function owns the objective and style terms, which compliance does not code, once the risk manager has
confirmed them. For a new portfolio, the terms are first extracted and confirmed in the [new portfolio
review](new-portfolio-review.md).

## Materiality and exceptions
The statuses are those of [market risk](market-risk.md#materiality-and-exceptions): a **breach** is a reading beyond a
hard limit, an **alert** a reading beyond an internal limit, an **exception** is any reading the rules flag for
attention today, and a **watch item** is a reading beyond an early warning, or a pattern worth watching. Each rule is a
[governed parameter](../framework/08-controls.md#governed-parameters). **The example values below are illustrative and
are not recommendations;** each risk function sets its own.

| Kind of rule | Example (illustrative) | What it catches | What it gives |
|---|---|---|---|
| Material shortfall | Cumulative shortfall net of fees against benchmark or objective, larger than a set size set against the tracking error and the tolerance clients are known to hold; its t-statistic is shown beside it | Missing the promise by enough to matter, whatever the strength of the evidence | Exception |
| Significant shortfall, not material | A t-statistic below a set level such as -2, on a shortfall smaller than the set size | Missing the promise by more than noise, but by little | Watch item |
| Shortfall not yet significant | A shortfall over the rolling window, on both short windows, or in several consecutive periods | A shortfall that may become significant | Watch item |
| Peer position | The bottom quartile of the peer group over a stated window of one to three years | Underperformance that clients act on before evidence accumulates | Watch item |
| Ex-post tracking error | Outside the range the mandate terms imply | Too much or too little active risk taken | Exception |
| Drawdown | Realised drawdown, absolute or relative, beyond its tolerance | Losses that end mandates | Exception |
| Active share | Falling for several consecutive quarters | A portfolio moving towards its benchmark | Exception |
| Source of return | A large share of gross excess return from active beta in factors outside the confirmed mandate terms, over several periods | Returns from the wrong sources | Exception; a single period is a watch item |
| Style consistency | Exposures outside the confirmed mandate terms | Style drift | Exception |
| Overdue action | An agreed action past its due date | Follow-up that has stalled | Exception |

The analytics engine triages issues for each portfolio, exceptions before watch items. Material issues come above
those that are not, and a significant issue above one that is not, because significance weighs both the size of a
shortfall and how long it has lasted. Issues where
the outcome and the way it was achieved both depart from the promise come first. Overdue actions are always shown, so
that the review starts from what was agreed last time.

## What the AI drafts
The AI drafts each item of the challenge pack. Every number in the draft appears in the facts beside it, so the
[grounding check](../framework/08-controls.md#the-grounding-check) would pass. **The fund and figures are
illustrative.** Fund G is an exception under the source-of-return rule.

| Fact | Value |
|---|---|
| Fund | Fund G |
| Excess return over benchmark before fees, last 12 months | 2.1% |
| Split of the excess: active beta from currency, after its holding cost / alpha | 1.6% / 0.5% |
| Return generator of the currency exposure | Market risk premium |
| Currency in confirmed mandate terms | Not part of the stated strategy |
| Average unhedged US dollar exposure | 14% of net assets |
| Currency at the previous review (minutes) | Recorded as to be hedged |

> Fund G returned 2.1% above its benchmark before fees over the last 12 months. Of that, 1.6% was active beta from
> currency, which is not part of its stated strategy; alpha was 0.5%. The currency return is a market risk premium, not
> selection skill. The fund held an average of 14% of net assets in unhedged US dollar exposure. The minutes of the
> previous review record that the currency exposure would be hedged.
> *Question: The previous review recorded that the currency exposure would be hedged. Why is it still held, and is it
> now intended?*

## Design choices
A risk function chooses how each of its performance measures is computed, whether in software it buys or builds
in-house, records the choice and tests it. Independent validation of the models sits outside the risk function, as set
out in [investment risk](../framework/02-investment-risk.md#scope-and-boundaries).

### Risk-adjusted measures
Each measure misleads in a known way.

| Measure | Use it for | Where it misleads |
|---|---|---|
| Information ratio | Benchmarked portfolios; the core measure of the pillar | Over short windows it is mostly noise, and a portfolio hugging its benchmark can show a high ratio on very little |
| Sharpe ratio | Absolute return and objective-based portfolios | Treats gains and losses alike, and flatters strategies whose losses are rare and large |
| Sortino ratio | Absolute return portfolios where losses matter more than gains | Needs a long history, because downside observations are few |
| Realised drawdown | Every portfolio, against its drawdown tolerance | Depends on the window, and says nothing about how long recovery takes |
| Up-market and down-market capture | Showing whether returns come from the way the portfolio behaves in rising or in falling markets | Few observations in each state make it unstable over short periods |

A portfolio is not judged on one measure. The measures shown for each portfolio follow its mandate: a benchmarked
portfolio leads with the information ratio and relative drawdown, an absolute return portfolio with the Sharpe or
Sortino ratio and absolute drawdown.

### Windows and significance
Every measure is shown over several windows, because each answers a different question. **The set below is an
illustrative setup;** each risk function chooses its own and holds it as a governed parameter.

| Window | What it is for | Where it is weak |
|---|---|---|
| 1 and 3 months | An early sign that something has changed | Mostly noise on its own |
| 12 months | The rolling window for relative return and drawdown | Still short against the time skill takes to show |
| 36 months | A fuller view of how the portfolio is run | Slow to show a change, and may span a change of manager or style |
| The mandate's own stated period | The period over which the promise was made, such as a rolling five years | May be longer than the portfolio's record |
| Since inception | The whole record, and the most data | Dominated by early periods, when the portfolio may have been small |

Relative return and drawdown are computed every day over the rolling window, so that a shortfall reaches watch as soon
as it forms rather than at the end of a quarter.

Beside every information ratio, the **t-statistic** shows how much of it could be noise: the ratio times the square root
of the number of years measured. It is shown with the number of periods behind it, and not shown below a minimum
history, held as a governed parameter. At an information ratio of 0.5 it takes about 16 years to reach a t-statistic of
2, which is why skill shows only over a long horizon, as a return that repeats. Showing the statistic on every report
keeps one good period from being read as skill. It assumes returns that are independent from one period to the next;
overlapping windows and many portfolios tested at once make false alarms more likely, so it is evidence to weigh, not
proof.

A shortfall is read on three separate counts, and none stands in for another.

- **Evidence** is the same statistic applied to the shortfall: the cumulative shortfall over a window, divided by the
  tracking error scaled to the window's length. A shortfall is **significant** when the statistic falls below a set
  level, illustrated here as -2, on the rolling window or any longer one. It arrives sooner than evidence of skill: a
  shortfall of two tracking errors over one year is already significant.
- **Materiality** is the size of the shortfall against what was promised: a set size against the tracking error and
  against the tolerance a client or distributor is known to hold.
- **Action** is what the rules do with the two. A material shortfall gives an exception whether or not it is yet
  significant, and says how strong the evidence is; a significant shortfall that is not material gives a watch item. A
  count of losing periods throws away the size of each shortfall, and a manager with real skill still loses in many
  periods, so a run of periods gives a watch item only.

For a portfolio with an objective and no benchmark, the shortfall is set against the volatility of its return over the
objective.

### Benchmarks and peer groups
A benchmark decides every relative figure, so it is tested before it is used and reviewed while it is used. A sound
benchmark is:

- **Specified in advance,** before the period it judges.
- **Investable,** so the portfolio could have tracked it instead, at a known cost.
- **Unambiguous,** with its constituents and weights known.
- **Measurable,** with its return computable as often as the portfolio's.
- **Appropriate to the style** the mandate describes.
- **Owned,** with the portfolio manager accepting it as the measure of the mandate.

A benchmark that cannot be held, such as inflation plus a margin, still judges the promise, and the [alpha and beta
method](alpha-and-beta-method.md#scope-and-basis) sets out how an investable stand-in serves for the split.

A peer group is tested in the same spirit: its members are chosen by stated criteria of strategy and vehicle, the
comparison includes portfolios that closed or merged during the period so that the survivors do not flatter the group,
and membership is reviewed on a set cycle.

### Linking attribution over time
Published linking methods give slightly different answers, so the method is stated, held as a [governed
parameter](../framework/08-controls.md#governed-parameters), and changed only from a recorded
effective date. The same applies to linking the lines of the [alpha and beta
split](alpha-and-beta-method.md#the-test-and-its-limits) over longer periods.

### Where the measures are weak
| Measure | Where it is weak, and which way it errs | How the function tests it |
|---|---|---|
| Attribution | Depends on the model and benchmark chosen; it errs either way | Comparing methods; testing the benchmark as above |
| Relative return | Short periods are noisy; it errs either way | Several windows; significance by the t-statistic; runs of periods as a watch only |
| Ex-post tracking error | Depends on the window, and is noisy over short ones; it errs either way | Several windows; comparison with ex-ante from market risk |
| Risk-adjusted ratios | Rare large losses are understated until they happen | Reading them beside drawdown and stress |
| Peer comparison | Peer groups can be poorly matched, and survivors overstate the group's return | Membership criteria and a survivorship check |
| Factor exposures | Depend on the baskets and the estimated betas; they err either way | Comparing with a regression on portfolio returns |
| Challenge packs and minutes | A pack can put weight on the wrong source of return; minutes can be only as complete as the risk manager's notes | A sample reviewed against the facts, the record and the notes; seeded packs with a wrong source of return |
| Extracted mandate terms | The AI can miss or misread a term, which would make every later test wrong | Confirmation by the risk manager before the terms are used; the list of expected terms, which shows a missed term as a gap |

## Controls and measures specific to this pillar
The general [controls](../framework/08-controls.md) apply in full. This pillar adds five.

- **Mandate terms are confirmed before use.** No test runs against extracted terms until the risk manager confirms them
  and every expected term is found or resolved, each term links to its source passage, and a change to the documents
  triggers re-extraction with the differences shown.
- **Evidence is independent.** The challenge pack is built from the risk function's own data, not from material the
  portfolio manager supplies.
- **Questions are chosen by the risk manager.** Drafted questions are proposals; the risk manager decides what to ask.
- **Watch list exits are decided.** A portfolio leaves the watch list only by the head of risk's recorded decision, not
  because its actions were closed automatically, whichever workflow added it.
- **The split reconciles before drafting.** The lines of the [alpha and beta](alpha-and-beta-method.md) split must sum
  to the gross return, and alpha must show no exposure to a declared factor, within stated tolerances, before the AI
  drafts from them. A split that fails is an exception in its own right. A missing-factor flag goes to the risk manager.

Of the [four dimensions](../framework/07-redesign-method.md#four-dimensions) a redesigned workflow is measured on,
influence matters most here, because the purpose of the review is to change what happens.

| Dimension | Measure for this pillar |
|---|---|
| Influence | Issues raised in reviews, and actions completed |
| Influence | Share of review time spent on the risk function's agenda |
| Speed | Working days from preparation to agreed minutes and actions |
| Quality | Drift or underperformance first identified outside the risk function |
| Capacity | Reviews held per quarter at full depth |
| Pillar-specific | Share of agreed actions closed by their due date; time on the watch list before an outcome |

## Sources
- Grinold, R. and Kahn, R. (2000). *Active Portfolio Management*, 2nd edition. McGraw-Hill. Ex-post tracking error, the
  information ratio and its significance as evidence, not proof, of skill.
- Brinson, G., Hood, L. and Beebower, G. (1986). Determinants of Portfolio Performance. *Financial Analysts Journal*.
  Attribution by decision into allocation and selection.
- Cremers, M. and Petajisto, A. (2009). How Active Is Your Fund Manager? A New Measure That Predicts Performance.
  *Review of Financial Studies*. Active share as a measure of how far holdings depart from the benchmark.
- Sharpe, W. (1994). The Sharpe Ratio. *Journal of Portfolio Management*. Return per unit of total risk.
- Sortino, F. and Price, L. (1994). Performance Measurement in a Downside Risk Framework. *Journal of Investing*. Return
  per unit of downside risk against a target.
- Bailey, J. (1992). Evaluating Benchmark Quality. *Financial Analysts Journal*. The properties of a sound benchmark.
- Brown, S., Goetzmann, W., Ibbotson, R. and Ross, S. (1992). Survivorship Bias in Performance Studies. *Review of
  Financial Studies*. How dropping closed portfolios flatters a peer group.
- Carino, D. (1999). Combining Attribution Effects Over Time. *Journal of Performance Measurement*. Linking
  single-period attribution so that it sums over longer periods.
- Menchero, J. (2000). An Optimized Approach to Linking Attribution Effects Over Time. *Journal of Performance
  Measurement*. An alternative linking method, and why methods differ.
