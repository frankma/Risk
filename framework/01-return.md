# How return is earned

## The essentials
Fundamentally, two decisions drive a portfolio's return: **top-down investment views** on which markets to hold, how
much and for how long, and **bottom-up security selection** within them. They call on different skills, often sit with
different decision-makers, and must work together toward one result.

Loosely, top-down views earn **beta**: any return above the risk-free rate that an ETF or a future could have delivered,
paid by market risk premia and style premia. Bottom-up selection earns **alpha**: the return left once beta is carved
out.

[Performance risk](../pillars/performance-risk.md) splits each portfolio's return into beta and alpha through three
stacked portfolios: the benchmark portfolio's return above the risk-free rate is policy beta, the increment from it to
the top-down portfolio is active beta, and the increment from the top-down portfolio to the real portfolio is alpha.
Each call can then be judged on its merits and attributed to its decision-maker. The [alpha and beta
method](../pillars/alpha-and-beta-method.md) shows how the three portfolios are built and the split computed.

The rest of this chapter is the detail behind these points.

## What are the two sources?
Every part of a portfolio's gross return, after trading and financing costs and before fees, lands in exactly one place
in this breakdown, apart from the risk-free return, the cost of holding beta and holdings that are not publicly traded.

- **Portfolio return**
  - **Top-down views**, loosely beta: paid by market risk premia and style premia
    - **Policy beta**, set in the mandate
    - **Active beta**, tilts, timing and the beta the picks carry
  - **Bottom-up selection**, loosely alpha: what selection adds once top-down is out

Active beta sits under top-down views because it is beta, though not all of it was a top-down call; some comes from the
picks themselves. Beta does not mean passive, nor free of skill: a well-timed allocation is a good beta call.

## What generates return?
Three return generators pay the two sources: market risk premia and style premia pay beta, and selection skill pays
alpha.

| Generator | What it is | Why it pays | Source |
|---|---|---|---|
| **Market risk premia** | The return for holding a market: the equity premium, the term premium in rates and the credit premium in spreads. Currency exposure is tagged here by convention | It compensates for losses that arrive in bad times, when they hurt most | Beta |
| **Style premia** | The return of a rule that an index or basket can follow: value, momentum, size, carry, and the premium for holding less liquid public securities | Disputed: a risk, or a pattern in investor behaviour that persists; the framework takes no side, because the method needs only that an ETF or a future can deliver it | Beta, once declared as a factor |
| **Selection skill** | The return from choosing between securities that share the same exposures | One investor finds a wrong price before others do. Measured against the market, before costs and with the market's holdings unchanged, it is zero-sum: what one manager gains, another loses | Alpha |

The line between style premia and selection skill moves. A return counts as alpha until an ETF or a future can replicate
it and it is declared as a factor; from then on it is a style premium. Value was once called alpha. So alpha, being what
is left once beta is carved out, also holds luck and any premium no instrument can yet deliver: the premium for less
liquid securities is often one, and the holdings that [liquidity risk](../pillars/liquidity-risk.md) flags are [marked
in the split](../pillars/alpha-and-beta-method.md#the-test-and-its-limits). Only significance over several periods
separates skill from the rest.

A generator is not a decision. The mandate, the manager or the picks may have set how much of a premium a portfolio
holds, and [who chose it](01-return.md#who-chose-each-part) is a separate question. Skill in tilts and timing shows in
that choice, and the premium pays it, through active beta.

## How does each generator fail?
| Generator | How it fails | Where it is watched |
|---|---|---|
| **Market risk premia** | A large drawdown when the economy or the markets turn, with equities, rates and spreads often moving together | Market risk's [stress tests](../pillars/market-risk.md#stress-and-reverse-stress) and its rule on drawdown headroom |
| **Style premia** | Long periods that pay nothing, and sharp reversals when many holders leave at once. The premium for less liquid securities is lost when they must be sold | The stress tests, the [firm's footprint](../pillars/integrated-view.md#the-firms-footprint) and [liquidity risk](../pillars/liquidity-risk.md) |
| **Selection skill** | It decays as others find the same prices, crowded books lose together, and one period's result is mostly noise | Performance risk's [significance tests](../pillars/performance-risk.md#windows-and-significance) and the firm's footprint |

[Performance risk](../pillars/performance-risk.md) puts a different question to the portfolio manager for each
generator. Of a market risk premium: was the exposure chosen, and can the mandate bear its drawdown? Of a style premium:
is it in the mandate terms, and how crowded is it? Of selection skill: is it more than noise, and does it cover the fee?

Across portfolios, the [integrated view](../pillars/integrated-view.md#what-the-firm-is-paid-for) reads the split by
strategy to show what the firm is paid for.

## Who chose each part?
Top-down return has two parts, according to whose call it was.

- **Policy beta, set in the mandate.** The return, above the risk-free rate, of the benchmark or strategic allocation in
  the portfolio's governing documents. A client, an asset owner or a chief investment officer may have set it; for a
  pooled fund, the manager set it at launch and investors accepted it when they bought. Whoever chose it, it is part of
  the promise and earns no one credit.
- **Active beta, the top-down calls.** The return the top-down portfolio adds to the benchmark portfolio: tilts, which
  are standing positions against the allocation; timing, which is changing exposure over time; and the beta the security
  picks carry, since the top-down portfolio holds all of the real portfolio's exposure. It is one line, not split
  between them. A pure stock picker still has sector and style positions, because the picks add up to them: a manager
  who picks cheap small companies earns value and size premia, which are beta however the picks were made. Active beta
  is attributed to whoever holds the portfolio's top-down decisions: a chief investment officer or an allocation
  committee for an overlay, or the portfolio manager. Of any large exposure in it, the risk manager asks whether it was
  meant: a value tilt in a growth portfolio is a question for the portfolio manager. Active beta is read against the
  risk budget like any other bet, and an exposure outside the confirmed mandate terms fails the style check.

Alpha is attributed to whoever selected the securities. A portfolio's active return is active beta plus alpha, after the
cost of holding the beta.

A portfolio manager has every reason to read good returns as skill, so [performance
risk](../pillars/performance-risk.md) measures the split from the risk function's own data and challenges what it shows.

## How does one holding split?
A holding's weight, not its return, is divided across the [three stacked
portfolios](../pillars/alpha-and-beta-method.md#the-three-portfolios), and the return follows from the weights. In the
method's [worked example](../pillars/alpha-and-beta-method.md#building-the-top-down-portfolio), the portfolio's 5.0% in
one security splits into 2.4% held by the benchmark portfolio, 0.6% added by the top-down portfolio's larger weight in
its sector and 2.0% chosen by selection. Across that sector, the 1.25% return splits into 0.87% from the benchmark
portfolio, which is the risk-free return and policy beta together, 0.27% active beta and 0.11% alpha.

## Sources
- Sharpe, W. (1991). The Arithmetic of Active Management. *Financial Analysts Journal*. Before costs, active returns
  measured against the market sum to zero.
- Pedersen, L. (2018). Sharpening the Arithmetic of Active Management. *Financial Analysts Journal*. Why the zero-sum
  result holds only while the market's holdings do not change.
- Ilmanen, A. (2011). *Expected Returns: An Investor's Guide to Harvesting Market Rewards*. Wiley. Market and style
  premia, why each may pay and how each has failed.
- Ang, A. (2014). *Asset Management: A Systematic Approach to Factor Investing*. Oxford University Press. Premia as
  compensation for losses in bad times.
- Lakonishok, J., Shleifer, A. and Vishny, R. (1994). Contrarian Investment, Extrapolation, and Risk. *Journal of
  Finance*. The behavioural explanation of the value premium, against the risk explanation of Fama and French.
- Amihud, Y. and Mendelson, H. (1986). Asset Pricing and the Bid-Ask Spread. *Journal of Financial Economics*. The
  premium for holding less liquid securities.
- Brinson, G., Hood, L. and Beebower, G. (1986). Determinants of Portfolio Performance. *Financial Analysts Journal*.
  The split of active return into allocation and selection.
- Sharpe, W. (1992). Asset Allocation: Management Style and Performance Measurement. *Journal of Portfolio Management*.
  Return explained by exposure to asset class indices, with selection as what is left.
- Fama, E. and French, K. (1993). Common Risk Factors in the Returns on Stocks and Bonds. *Journal of Financial
  Economics*. Style factors such as value and size as sources of return that an index can hold.
- Grinold, R. and Kahn, R. (2000). *Active Portfolio Management*, 2nd edition. McGraw-Hill. The link between the
  information ratio, time and statistical significance.
