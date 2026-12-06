# Principles

## The essentials
AI changes investment risk work when a workflow is **redesigned** around it, not when it is **inserted** into the
workflow as it stands. The unit of change is the workflow, not the task.

| # | Principle | In one line |
|---|---|---|
| 1 | Redesign, don't insert | Start from the outcome, then rebuild the steps. |
| 2 | The analytics engine computes, the AI investigates and drafts, a person judges | Each kind of work goes to its owner, on one unified system of data and logic. |
| 3 | A number that cannot be reproduced is rejected | Every figure traces to a recorded computation, stored with its lineage; generated text is checked against it, though the check cannot see what was left out. |
| 4 | The system checks everything; people judge the exceptions | The analytics engine triages every portfolio; a person prioritises and judges what is material. |
| 5 | Decide what the risk manager's time is for before starting | Time that is not directed is absorbed by existing work. |
| 6 | Build what the manual process could not do | Every portfolio checked, every exception investigated, every document read. |
| 7 | Hand over judgement, not documents | The facts sit once in the shared record; what passes between people is a question, a challenge or a decision. |

Once the system produces the outputs, the risk manager's time goes to prioritising and judging what matters, bringing
clarity to the risks being taken, challenging with evidence and deciding what the system flags.

[Working with AI](06-working-with-ai.md) follows with how people and the AI work together.

## Seven principles
### 1. Redesign, don't insert
**What it means.** A workflow exists to deliver an outcome, such as a decision made, a limit enforced or a portfolio
manager challenged. A redesign starts from that outcome and asks which steps it actually needs, rather than starting
from the existing steps and asking which of them AI can speed up.

**In practice.** Each workflow is redesigned end to end, using the [redesign method](07-redesign-method.md): unused
outputs are stopped (step 2), and steps that exist only because the old process was slow are removed rather than
automated (step 4).

**Why inserting fails.** A tool placed inside a workflow that was designed for a manual process leaves that process's
constraints in place. A report whose commentary is drafted faster still waits for data to be gathered, for work to pass
between people and for review queues, so it arrives on the same day and says the same thing.

### 2. The analytics engine computes, the AI investigates and drafts, a person judges
**What it means.** Each kind of work goes to its owner: the analytics engine, the deterministic part of the system,
computes; the AI, which here means the language model, investigates through the analytics engine, drafts, extracts and
challenges a conclusion against the data; and the risk manager judges, escalates and signs off. When the AI's work needs
a figure, the AI runs the analysis through the analytics engine and computes none of its own, beyond the simple
combinations of computed figures that the grounding check recomputes. Statistical models belong to the analytics engine,
as [working with AI](06-working-with-ai.md#the-essentials) sets out.

**In practice.** Each step of a redesigned workflow is assigned to exactly one of the three owners. Where a step mixes
kinds of work, it is split. A system in which the AI computes figures of its own, or in which a person re-types figures
that the analytics engine produced, has the wrong owner for that step. A step a rule fully determines, such as which
analyses run for an exception or whether a notice may go out, belongs to the analytics engine. The AI's steps are those
that need reading, choosing or writing. [Working with AI](06-working-with-ai.md) sets out how the person and the AI then
work together.

**One unified system.** The analytics engine is the firm's one unified system: one set of data and one set of logic,
versioned together and open to everyone who works on a portfolio. It may rest on several systems, vendor tools included,
so long as one record holds every output with the lineage that produced it. The same data and the same logic give the
same figure, for anyone, at any later date. That is what lets everyone see the same numbers before a trade, and what
lets any past figure be shown again exactly, as [data integrity](03-data-integrity.md#versioned-as-known) sets out.

### 3. A number that cannot be reproduced is rejected
**What it means.** A risk output with a wrong figure in it is worse than no output. Every figure has a recorded
computation behind it, with the data snapshot, the version of the logic and parameters, and the date of any model
estimate it ran on, and its result is stored, so the figure that was shown can be shown again exactly. Where the logic
is deterministic, a rerun matches the stored result; where a model re-estimates over time, the stored output is the
record. Generated text passes the grounding check before anyone sees it, and text with a figure that cannot be
reproduced is rejected. The same holds for what a change came from: a draft says so only where an attribution or
decomposition computed it, and a cause beyond that is a person's judgement.

**What the check does not show.** It shows that each figure, direction, attribution and severity word traces to the
facts. It does not show that the text is complete, rightly weighted or fairly framed: omission, wrong emphasis, a wrong
driver and misleading framing are left to the person who reviews it, so review is never a formality.

**In practice.** [Working with AI](06-working-with-ai.md#where-a-figure-may-come-from) sets out where a figure may come
from, and [controls](08-controls.md#the-grounding-check) how the check works. The check, and the other controls that
make it safe to rely on generated text, are what allow manual checking to be reduced.

### 4. The system checks everything; people judge the exceptions
**What it means.** The analytics engine checks every portfolio against every threshold that applies to it and triages
the results and shows any check it cannot run as not assessed; the AI investigates each item, and a person prioritises
and reviews what is material.

**In practice.** The main output of a monitoring workflow is a triaged exception queue with an explanation for each
item, not a long pack. The materiality thresholds that decide what counts as an exception are set by the risk function
and governed as parameters. The [market risk](../pillars/market-risk.md) chapter applies this to daily monitoring.

### 5. Decide what the risk manager's time is for before starting
**What it means.** A redesign changes what a risk manager spends time on, and time that is not directed is absorbed by
existing work. The use of the time is a design decision, made at the start rather than discovered at the end.

**In practice.** The risk function records the plan before the redesign and tracks it afterwards, as the redesign
method's [plan for the risk manager's time](07-redesign-method.md#a-plan-for-the-risk-managers-time) sets out.

### 6. Build what the manual process could not do
**What it means.** Doing the old process faster has a ceiling: at best the old output arrives sooner. A redesign also
looks for what the manual process could not do at all, because it needed more data, more frequent checks or more
connections than people could manage.

**In practice.** Once the analytics engine covers every portfolio every day, liquidity can be monitored daily, with a
stress test the day an event fires a trigger rather than at each periodic one, and signals can be connected across
market, liquidity and performance risk to see where they combine. The [integrated view](../pillars/integrated-view.md)
is the clearest example. The AI adds work of another kind: every item in a pillar's queue and in the integrated view
arrives investigated, every governing document, notice and set of minutes is read into records the analytics engine can
test, and every explanation a portfolio manager gives can be tested against the data.

### 7. Hand over judgement, not documents
**What it means.** Once the analytics engine computes and the AI writes, a document passed from one person to another
holds nothing its reader could not ask for. A reader who summarises what they receive, often with an AI of their own,
shows that it should not have been sent. The facts sit once in the **shared record**: what the analytics engine
computed, each item in the queue with its account and the runs behind it, and every judgement, decision and agreed
action on it, including the function's record of earlier decisions. Each reader reads the items for the portfolios they
are entitled to, and asks their own questions of it in the [investigate
mode](06-working-with-ai.md#three-modes-of-working). What passes between people is judgement: a question, a challenge,
an escalation, or a decision and its reasons, each linked to the items it concerns.

**In practice.** A message to a portfolio manager carries the question and links to the item; it does not retell the
facts. A committee or board receives a **decision paper**: what it must decide, the risk function's view and the
reasons, with each figure linked to the record, and its minutes record the decision. Documents the firm owes outside,
such as reports to clients and regulators, follow their own rules. A body that does not read the record, such as a
trustee or a client, receives a document drawn from it, with the same figures, each traceable to the record. An item
reaches readers outside the risk function only once a person has signed it off, or under a governed rule, as
[controls](08-controls.md#sign-off-points) sets out. Each workflow's output is defined by which items in the record each
reader reads and what judgement goes to whom.

## What the risk manager adds
In a redesigned process the system produces the outputs, and the risk manager's time goes to the work only a person can
do, in both of the function's [purposes](00-philosophy.md#why-a-risk-function-exists): challenge and service.

The value a risk manager adds is not the sign-off. The sign-off is how a person is held accountable for an output; what
they add is what goes into it.

- **Judging what matters to the portfolio and its intended risk profile.** The analytics engine triages readings by
  their size against a threshold; the risk manager prioritises what to act on first and decides whether a reading
  matters for this portfolio, given the risks its mandate intends. That means telling intended risk from unintended,
  telling signals that are connected from signals that merely appear together, and seeing when a drafted explanation
  gives weight to the wrong driver, which the grounding check cannot test.
- **Bringing clarity to the risks being taken.** Every unit of active risk should be paid for ([belief
  3](00-philosophy.md#beliefs)). The risk manager makes clear which risks a portfolio runs, whether they were chosen,
  what each uses of the budget and whether it is paid for. Before a trade, a what-if shows what a position adds and what
  it crowds out of the budget; after it, the review shows which bets earned their risk. That clarity lets the portfolio
  manager take risk deliberately.
- **Challenge that changes decisions.** Evidence put to the portfolio manager, and escalation where an issue stays
  unresolved. Influence is the dimension of [value](07-redesign-method.md#four-dimensions) closest to the function's
  purpose.
- **Deciding what the system flags, and in what order.** The thresholds that decide what reaches the queue, the triage
  that orders it, the patterns that connect the pillars and the calibration of scenarios are where judgement is written
  down. They filter what the risk manager sees, not what the portfolio may hold, and the risk function designs, tests
  and owns them, which is where its [independence lives](09-decision-rights.md#independence-lives-in-the-rules).
- **Judgement where the data runs out.** Shock sizes, how plausible a reverse stress is, regime changes, crowded exits
  and the direction in which each model errs ([beliefs 4 and 8](00-philosophy.md#beliefs)) have no history for the
  engine to compute from.

Deciding what the system flags matters most, because it scales: done well, it makes a risk manager's judgement apply
across every portfolio every day, not only to the portfolios they had time to look at.

Which rights the risk manager holds is set out in [decision rights](09-decision-rights.md#roles), and how their time is
planned in the redesign method's [plan for the risk manager's
time](07-redesign-method.md#a-plan-for-the-risk-managers-time).

## Sources
- Hammer, M. (1990). Reengineering Work: Don't Automate, Obliterate. *Harvard Business Review*. Rebuilding a process
  around what a technology makes possible, instead of automating the steps of the old one.
