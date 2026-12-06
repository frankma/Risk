# Philosophy

## The essentials
In asset management, two decisions drive a portfolio's return: top-down investment views and bottom-up security
selection. The risk function exists to **challenge** those decisions against the mandate, while **serving** the
investment function with insight into the risks it takes. These two purposes meet across the full **investment cycle**:
**construct** before a trade, **oversee** during the investment and **assess** after it.

Throughout the cycle, the investment and risk functions draw independently on one **unified system**: one analytics
engine and one set of governed analyses, which compute every figure. People work in it **augmented by the AI**: the AI
investigates iteratively through the engine and drafts, adding breadth and depth, while people check the work, challenge
it, decide and stay accountable.

With the figures shared, the risk function's true value lies in **insight**: out of millions of numbers, its work
condenses each portfolio into the few that matter, drills into where its risk and return come from, and connects the
risk taken to the return earned.

## Why a risk function exists
- **Challenge.** An independent test, for the firm's governance and its clients, of whether the investment decisions in
  every portfolio take the risks its mandate intends, in the size it can bear. Where they do not, the function puts the
  evidence to the portfolio manager, and escalates what stays unresolved.
- **Serve.** Insight into the risks the investment function takes, brought to its decisions: what could happen, what
  each position adds and whether the risk is paid for, before and after the trade. It comes from understanding the
  strategy well enough to say "yes, and size it like this", not only "no".

Both rest on the same measures. Challenge escalates, service informs, and the portfolio manager decides what to hold.
Independence is what makes the service credible, and independence rests on the decisions only the risk function may
make, which [decision rights](09-decision-rights.md) sets out. The two purposes meet across the investment cycle:

| | Stage | Purpose | What risk provides |
|---|---|---|---|
| Before | **Construct** | Serve | What-ifs and marginal risk before the trade, on analyses the risk function owns and anyone can trace: what this position adds to risk and to time to sell, and what it crowds out of the budget |
| During | **Oversee** | Challenge | Risk against budgets and limits, monitored daily; what matters is challenged with the portfolio manager and escalated where it stays unresolved |
| After | **Assess** | Serve and challenge | Attribution after the period, at any level from a single bet to the whole firm: return split into beta and alpha; return per unit of risk; and significance over several periods, which shows how far the result could be luck. The portfolio manager review puts the findings to the portfolio manager |

## How the work is done
**Decisions, not departments.** A risk function is defined by the decisions it must make, not by titles, teams or who
does the work: what counts as an exception, whether a reading matters, what to challenge and what to escalate. Each
decision has a named decision-maker, accountable for it and independent of the investment line; who does the work, and
how it is organised, is for each firm to decide, as [decision rights](09-decision-rights.md) sets out.

**A unified, augmented system.** The investment and risk functions draw on one analytics engine and one set of governed
analyses, each independently: the investment function runs its own what-ifs and reads its own attribution, and the risk
function owns the analyses and challenges what they show. The analytics engine computes every figure for every
portfolio every day where its data and the measure apply, and shows any other as not assessed. People work with the AI,
which investigates like an analyst: it reads the findings, chooses the next analysis from a governed list, runs it
through the engine and reads the result, until the picture holds. Then it drafts, and a person receives a finished case
rather than a raw alert: they weigh it against the rest of the queue, check it against the facts, challenge it and
decide, and are accountable for the decision. Every figure the AI reports traces to a recorded computation, and the AI
never sets a rule. The AI adds breadth and depth, taking on for every item the small steps of reading, connecting and
following up that were never worth a person's time, and weaving them into one integrated web of signals, as [working
with AI](06-working-with-ai.md) sets out. Every workflow is designed this way from the start.

## Beliefs
Each of the eight beliefs below is a deliberate choice, and together they are the framework's fundamentals: where no
limit, guideline or regulation settles a question, they decide, and every model and every rule the risk function writes
is judged against them.

1. **The mandate, not the risk function or its managers, sets the risk appetite.** Appetite belongs to the client,
   expressed as a benchmark, a tracking error budget, a drawdown tolerance, guidelines and liquidity terms. For a pooled
   fund the firm writes the mandate at launch, and from the day investors subscribe it binds the firm as a client's
   would. Where the documents are silent on a term, the risk manager proposes one from what the mandate intends and the
   head of risk approves it. The capital at risk is the clients', not the firm's. Whatever its cause, a risk is measured
   by what it does to the mandate.
2. **Intended risk is the product; unintended risk is the hazard.** Clients hire the investment team for the bets it
   means to take. The first job is to find the ones nobody chose: a value tilt in a growth portfolio, a rates bet in a
   credit portfolio, a crowded factor riding along with stock picks.
3. **Active risk must earn its place.** There is no free lunch: excess return comes only from taking risk. The reverse
   holds too: every unit of active risk should be paid for by expected return, and a risk that adds none is a cost the
   client bears for nothing.
4. **The tail and the path decide outcomes.** A strategy with a good expected return is worth nothing to a client who
   leaves after a drawdown beyond their tolerance, before that return arrives. Mandates end on drawdowns and stress, not
   on average days, so positions are sized to survive the paths that end mandates, not only the average path.
5. **Liquidity is part of the promise.** A fund that offers daily dealing on assets that take weeks to sell has made a
   promise it must be able to keep. Asset liquidity is matched to the calls the portfolio can face under stress,
   redemptions and margin among them, not in calm markets.
6. **Portfolios don't net.** One client's money never offsets another's. Across portfolios the firm measures its
   footprint (concentration, liquidity, crowding) and never takes diversification credit.
7. **Stable over precise.** Portfolio managers act on changes in risk, so a risk figure should move only when markets or
   positions do. One that jitters with sampling noise loses their trust faster than one that is slightly off, as long as
   it still moves when the risk does.
8. **Every model is wrong in a known direction.** History is a prior, not a forecast. A risk function states which
   assumptions bind and which way they err, and covers the rest with stress and reverse stress: what would break this
   mandate?

## What every piece of risk work provides
Three dimensions apply in every pillar. All of them assume the basics: data checked before use, models tested against
outcomes, and every figure traced to a run that can be reproduced, as [data integrity](03-data-integrity.md) and
[controls](08-controls.md) set out.

| | Dimension | The question it answers |
|---|---|---|
| 1 | **Condensation** (summarise) | What are we exposed to, and how much could we lose against the mandate? |
| 2 | **Drill-in** (decompose) | Where do risk and return come from, and were they intended? |
| 3 | **Connection** (over time) | Is the risk we take paid for by the return we earn? |

The analytics engine provides all three for every portfolio; the AI makes them readable and answers questions on demand,
so drill-in is open to anyone entitled to the portfolio.

### 1. Condensation
**Millions of numbers become a few that people can act on, without losing what matters.** A portfolio needs summaries in
three families: risk, exposure and liquidity.

| Measure | Family |
|---|---|
| Ex-ante tracking error | Risk, active |
| Active share | Exposure, active |
| VaR, expected shortfall, maximum drawdown | Risk, absolute |
| Equity beta, duration, duration times spread | Exposure |
| Time to sell | Liquidity |
| Redemption coverage | Liquidity |

*It fails* when the summary hides what it should show, or moves for no reason. *The test:* the number moves when the
risk moves, and any other movement stays within a stated tolerance (belief 7).

### 2. Drill-in
**Any number opens on demand, the pieces add up, and each piece has a decision-maker.**

- **Risk factor decomposition.** Tracking error split into factors (market, style, sector, country, currency, rates,
  spreads) and stock-specific risk. Under the convention the firm names, such as Euler allocation, the shares sum to the
  whole: for instance, 55% sector bets, 25% currency, 20% stock selection (illustrative figures). A large share that no
  one meant to take is what belief 2 asks the function to find.
- **Performance attribution.** Active return split two ways, under a named convention such as Brinson for the decision
  split: by decision, into allocation and selection, and by factor, into exposure × factor return plus the specific
  return.

The factor split uses the risk decomposition's factors and decision-makers, so the risk a bet takes and the return it
earns sit side by side. [How return is earned](01-return.md) shows how a holding divides between top-down and
bottom-up, and its [method](../pillars/alpha-and-beta-method.md) joins the two splits. *It fails* when the parts do not
sum to the whole, or a residual nobody can explain is left over. *The test:* every decomposition reconciles, within a
stated tolerance.

### 3. Connection
**Exposure, risk and performance on one timeline, in one language.** Each is credible only through the others, and
together they test belief 3. The links are return per unit of risk, by bet and by manager; the [risk
budget](../pillars/market-risk.md#workflows-in-this-pillar) against return; each forecast against its [realised
counterpart](02-investment-risk.md#the-three-pillars); and drawdown against tolerance.

*It fails* when risk and performance come from different systems and cannot be reconciled. *The test:* any period's
return and any period's change in risk can be explained by the same factors and decision-makers.

### The firm view
Portfolios don't net (belief 6), so the firm's footprint across them is read on its own, as the [integrated
view](../pillars/integrated-view.md#the-firms-footprint) sets out.

## Boundaries
Neither the numbers nor the AI replace judgement; they show people where to look. Some things they cannot settle: regime
changes, crowded exits, liquidity in a panic, the next crisis that history never showed. Nor can any check prove that an
explanation is complete, or that it names what matters most; the person who signs it off answers for that. Where the
numbers run out, people decide, informed by stress and reverse stress rather than replaced by them: the portfolio
manager what to hold, the risk committee what is escalated to it.

## Sources
- Fama, E. and Jensen, M. (1983). Separation of Ownership and Control. *Journal of Law and Economics*. Separating the
  management of decisions from their control, which defines a function by the decisions it holds.
- Grinold, R. and Kahn, R. (2000). *Active Portfolio Management*, 2nd edition. McGraw-Hill. The information ratio,
  active risk and its allocation to bets.
- Litterman, R. (1996). Hot Spots and Hedges. *Journal of Portfolio Management*, special issue. Decomposing risk into
  contributions that sum to the whole, and marginal risk for decisions before the trade.
