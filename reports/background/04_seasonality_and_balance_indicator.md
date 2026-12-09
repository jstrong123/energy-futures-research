# Seasonality in inventories and the balance indicator

## Summary

Oil inventories follow the seasons. A build of two million barrels in March is normal. The same build in July is not. So a raw weekly change tells you little about whether the physical market is tightening or loosening. You must compare each week with what is normal for that time of year.

This note covers how practitioners do that, and what I recommend for your tightening, neutral or loosening indicator. In short, I recommend a simple z-score on the weekly change in US commercial crude stocks. Compare each week with the same weeks in the previous five years. Divide by the usual spread of those changes. Call it loosening above plus one, tightening below minus one, and neutral in between. The rule is drafted into METHODOLOGY.md section 3.

I also ran a quick check of how often this rule fires. That check describes the rule. It does not tune it. The thresholds were set in advance.

## 1. How big is the seasonal pattern?

I calculated this from EIA's weekly series for US commercial crude stocks (WCESTUS1), using the 883 weekly changes from 2010 to late November 2026. The calculation is mine.

The average weekly change by month, in millions of barrels:

- January to April: builds, averaging roughly plus 1 to plus 3 million barrels a week. February is the largest, near plus 3.1.
- May: close to flat, slightly negative.
- June to September: draws, averaging about minus 2.4 in June and minus 2.2 in July, easing to about minus 0.6 in September.
- October and November: builds again, about plus 2.0 and plus 0.7.
- December: a draw, about minus 2.3.

The typical size of a weekly change, measured by standard deviation, is about 5 million barrels. So the seasonal average of 2 to 3 million is meaningful but not huge next to normal week-to-week noise. That is why you need to scale by variability, not just subtract an average.

I do not explain the causes here. A common explanation is that refineries slow down for maintenance in spring and run hard in summer, but I did not find a source for it, so treat it as a guess.

The figure crude_stocks_seasonal.png shows the level of US commercial crude stocks by week of the year. A shaded band shows the range of 2021 to 2025, a line shows the average, and a second line shows 2026. The band is wide, about 70 million barrels in the early weeks of the year, and the average line rises into spring and falls through summer. The 2026 line starts well below the average, peaks above it in April, then drops below the whole band for several weeks around June and July before recovering.

## 2. How practitioners handle seasonality

I found four common approaches. EIA and CME publish the first one every week. The others are standard statistics, and I describe them from general knowledge, not a specific source.

### Approach A: deviation from the five-year average

This is the market convention. EIA's explanatory notes describe five-year high and low ranges. They show "the highest and lowest weekly stock levels for a given product by region over the equivalent week during the prior five years." EIA's weekly commentary then reports stocks as a percentage above or below the five-year average. For example, a July 2026 EIA note put commercial crude stocks at 411.7 million barrels, 6 percent below the previous five-year average of 2021 to 2025.

An older archived EIA methodology page, which I saw only through a search summary, says the ranges also reflect seasonal variation over the past seven years, and that seasonal factors were updated each October. That page dates from 2008, so the details may be out of date.

Strengths:
- Everyone uses it, so it is easy to explain and compare.
- It needs no statistics.

Weaknesses:
- It has no sense of scale. Is minus 6 percent unusual? You cannot tell without knowing normal variation.
- The five-year window is short and can include a freak year. A window ending in 2024 includes 2020.
- It mixes two ideas. A level deviation is the sum of many past weekly changes. It says how tight the market is now. It does not say what this week's report added.

### Approach B: z-score against the seasonal norm

Take the number for this week, subtract the average for the same weeks in earlier years, and divide by the usual spread. The result is the number of standard deviations from normal. A z-score of plus 2 means "unusually high for this time of year."

Strengths:
- It puts everything on one scale, so you can set the same threshold for every week and every series.
- It is closest in spirit to the "surprise" in the research. The earlier note explained that prices react to surprises, not raw changes.

Weaknesses:
- You need enough history to estimate the spread. Five years of weekly data gives only a few hundred points.
- It treats the past average as the market's expectation. The real market expectation comes from analyst surveys, which you do not have.

### Approach C: year-over-year change

Compare this week with the same week last year.

Strengths:
- Extremely simple. It removes seasonality automatically.

Weaknesses:
- It uses only one year, so it carries that year's noise. If last year was odd, this year looks odd in the opposite direction. This is called a base effect.
- After 2020, every comparison for 2021 was distorted.

EIA's own page on what drives crude prices notes that inventory levels are most useful when compared with prior-year levels in the same period. I saw that through a search summary only.

### Approach D: statistical seasonal adjustment

Use seasonal dummy variables or a decomposition method that separates trend, season and remainder.

Strengths:
- It uses all the data and handles trends properly.

Weaknesses:
- It is heavier, with more choices to tune and more room for mistakes. It also needs care to avoid look-ahead bias, since many methods fit the whole sample at once. This does not fit your preference for simple, readable code.

## 3. Recommended rule

I recommend approach B, built so it only ever uses past data.

### Step by step

For each weekly release:

1. Take the weekly change in US commercial crude stocks, excluding the SPR. This is this week's stocks minus last week's. Use millions of barrels.
2. Find the seasonal norm. Look at the same week of the year, plus the week before and after, in each of the previous five years. That is up to 15 changes. Take their average.
3. Find the usual spread. Take the changes in all weeks of the previous five years, subtract each week's own seasonal norm, and take the standard deviation.
4. Compute the z-score: this week's change, minus the norm, divided by the spread.
5. Classify. Above plus 1: loosening, which is bearish. Below minus 1: tightening, which is bullish. Otherwise: neutral.

Signs follow the physical logic. A build bigger than normal means more oil than the market needs, which loosens the balance.

### Why these choices

- **Crude stocks only to start.** EIA's identity says that the change in stocks equals production plus imports, minus refinery inputs and exports, plus the adjustment. So stocks already summarise the other crude items. Adding production, imports and inputs as separate inputs would count the same information twice. Production is also a model estimate, and its rounding changed in November 2024, as the first file explains.
- **A single input keeps the number of choices small.** That helps with your data-snooping rule.
- **Five years, plus or minus one week.** This follows EIA's five-year convention. The one-week window gives more data per estimate. These are conventions, not optimised values.
- **Threshold of one standard deviation.** It is the usual round number. I did not choose it by looking at returns.
- **Prior data only.** The norm for week t uses weeks before t. That keeps the indicator free of look-ahead bias. It also means the first valid score needs five years of history. EIA's stock series goes back to 1982, so you can use earlier years, such as 2005 to 2009, as a warm-up period and still start scoring on the first day of your analysis, 3 August 2011. You decided to do this. The warm-up data is used only to build the norm, never for results.
- **First-published values.** Use the numbers as released, dated by release time, as your timing rules require.

### An optional extended version

If you want a richer indicator, add two more z-scores computed the same way, and average the three with equal weights:

- Gasoline plus distillate stocks, combined. These show whether product markets are loose or tight.
- Product supplied, as a four-week average, compared with the same weeks in earlier years. EIA recommends the four-week average because the weekly figure is noisy.

Treat this as a second, separate version, and report both. Do not mix and match inputs after seeing results.

### Level versus change

Notice that the indicator uses the weekly change. That matches the idea of a "surprise," and it matches the announcement research. But the theory of storage in the earlier notes is about the level of stocks. Low stocks go with backwardation.

So I suggest keeping a second, separate variable: US crude stocks as a percentage above or below the five-year average, the same measure EIA and CME publish. Use it when you test the link between inventories and the futures curve. Use the weekly change z-score when you test the link between releases and price moves. Keep them apart, since they answer different questions.

## 4. What the rule does on real data

I ran the rule on the commercial crude stocks series for weeks from January 2015 to November 2026. That is 622 weeks. The aim was only to describe how it behaves. I did not compare it to returns, and I did not adjust it.

- With a threshold of plus or minus 1, about 62 percent of weeks are neutral, and about 19 percent each are tightening and loosening.
- For comparison, a threshold of plus or minus 0.5 would leave only 32 percent neutral. I did not choose it.
- A simple build-or-draw split is almost even: 49 percent builds and 51 percent draws.
- The z-scores have a standard deviation of about 1.25, not 1.0. That is a little wider than a perfect normal case. Part of the reason is that the spread is estimated from past weeks that have the seasonal norm removed, so it tends to be a bit small when applied to a new week. Another part is the 2020 shock. I did not test further.
- The raw weekly change and the z-score are highly correlated, at about 0.89. So the seasonal adjustment is not hugely different from raw changes in most weeks. Its value is in the weeks where season matters, such as a March build.
- In spring 2020, the score was strongly positive, which means loosening, for many weeks in a row. It reached about plus 4.3 in the week ending 10 April, and was at least about plus 2.8 in the weeks ending 27 March, 3 April and 17 April. That fits the storage glut in the previous file.

My code for this is a scratch script and not part of your project. If you want it, I can turn it into a function for fundamentals.py in the style you prefer.

## 5. Trade-offs and known weaknesses

- **Neutral is the biggest bucket.** About 62 percent of weeks have no signal. That is sensible, but it means the fundamental strategy trades often only about 38 percent of the time. Fewer trades mean lower statistical power.
- **Five years is a short memory.** The norm after 2020 includes the pandemic year. The window changes slowly, so the effect fades by 2026, but it is there in 2021 to 2025. A median instead of a mean would reduce this, at the cost of a less common method.
- **Structural change.** US production, exports and refining all changed a lot since 2010. The norm adapts over five years, but slowly.
- **The SPR is excluded.** SPR changes are policy decisions and are not seasonal. A large SPR release can offset commercial stocks. The indicator ignores this by design. If you want a total-stocks view, use WCRSTUS1, which includes the SPR, as a variant.
- **It is a proxy for a surprise.** As covered in the literature review, a better surprise measure needs analyst forecasts. A noisy proxy tends to weaken any measured effect.
- **Seasonality itself can change.** The calendar pattern shifts as the market changes, and a five-year window is slow to notice.

## Implications for this project

Use a z-score of the weekly change in commercial crude stocks, against the same weeks of the previous five years, with fixed thresholds of plus and minus one. Keep an extended three-component version only as a pre-declared second variant. Add the stocks-versus-five-year-average percentage as a separate level variable for testing the link to the term structure. Document that the warm-up uses data from before the 3 August 2011 start. Date every score by release time. State that the indicator is a proxy for a surprise, and that it excludes the SPR, production and imports by design. The draft is in METHODOLOGY.md section 3. Review it and decide whether you accept the choices before the backtest uses them.

## Sources

- EIA, WPSR Appendix B, explanatory notes (five-year ranges, weekly change definitions): https://www.eia.gov/petroleum/supply/weekly/pdf/appendixb.pdf
- EIA, Today in Energy, commercial crude stocks against the five-year average (July 2026): https://www.eia.gov/todayinenergy/detail.php?id=67805
- EIA, Today in Energy (related weekly summary): https://www.eia.gov/todayinenergy/detail.php?id=67868
- EIA archived methodology page on average inventory levels (2008; seen through a search summary): https://webarchive.library.unt.edu/eot2008/20081005191851/http:/www.eia.doe.gov/oil_gas/petroleum/data_publications/weekly_petroleum_status_report/avgrange.html
- EIA, "What drives crude oil prices: Balance" (seen through a search summary): https://www.eia.gov/finance/markets/crudeoil/balance.php
- EIA series page for commercial crude stocks, used for my calculations: https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=WCESTUS1&f=W
- EIA, Today in Energy on the crude oil adjustment and the stock identity: https://www.eia.gov/todayinenergy/detail.php?id=21472
- EIA FAQ recommending the four-week average of product supplied: https://www.eia.gov/tools/faqs/faq.php?id=1398&t=6
- CME Group weekly EIA commentary (five-year average comparisons; example): https://www.cmegroup.com/education/events/econoday/672426
