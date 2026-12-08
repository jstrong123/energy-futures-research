# Methodology

Living document. Update it whenever a definition, assumption or source changes.

## 1. Scope
- Instrument: WTI crude oil futures (NYMEX, ticker CL).
- Period: 2010-01-01 to present.
- Frequency: weekly master dataset (EIA fundamentals are weekly; futures are daily and aggregated or sampled to the weekly timeline; OPEC is monthly).

## 2. Timing and look-ahead rules
- EIA WPSR covers the week ending Friday and is released the following **Wednesday 10:30 ET** (delayed after US holidays).
- Each row stores `reference_date` (week ending) and `release_date`. Signals are tradable only from `release_date`.
- OPEC production (monthly, published in the MOMR roughly mid-month for the prior month) is lagged to its publication date, then forward-filled.
- TODO: record the exact release-date rule used, including holiday handling.

## 3. US Physical Balance indicator (Factor 1)
Inputs: weekly change in commercial crude stocks, SPR change, production change, net imports (imports minus exports), refinery input change, products supplied change, gasoline and distillate stocks.
- Output: tightening (bullish), neutral, loosening (bearish).
- TODO: define the scoring rule (e.g. z-scores versus the seasonal norm, then a threshold). Inventories are seasonal, so compare changes against the same weeks in prior years rather than raw changes.

## 4. Global Supply Conditions (Factor 2)
- Production deviation = actual OPEC production minus target (where a target exists).
- This is a supply-conditions factor, not the complete global balance.

## 5. Futures data
- Term structure: CL1 to CL4 prices; spreads such as CL1-CL2; classification into backwardation (front above deferred) and contango (front below deferred).
- Roll rule: TODO (e.g. roll N trading days before expiry). Returns must be roll-adjusted so that contract switches don't create artificial gaps.
- April 2020: front-month WTI settled negative on 2020-04-20. Treat this deliberately (flag, exclude from log-return calculations or use arithmetic changes) and document the choice here.

## 6. Technical indicators
20/50/200-day moving averages, RSI, momentum, trend identification, support/resistance, volume and open-interest changes.

## 7. Experiment
Three signal sets: fundamental, technical, combined.
- Metrics: directional accuracy, volatility, return, risk-adjusted return (Sharpe), maximum drawdown.
- Out-of-sample split and transaction costs are required.
- Conditional test: are technical signals more accurate when the fundamental signal agrees?
- Avoid data-snooping: record every parameter choice and how many variations were tried.

## 8. Coverage and definitions
- US is about 17% of global crude production, OPEC about 36-37% and US plus OPEC about 53-54%; the US is about 20% of global petroleum consumption.
- Crude-only and total petroleum/liquids are different measures. Production shares use crude; the consumption share uses total petroleum. Don't mix them.
- Not captured in the initial version: non-OPEC, non-US supply, global demand, China, and financial positioning.

## 9. Assumptions and limitations
_To be filled in as the project progresses._
