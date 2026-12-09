# What research says about inventories, term structure and futures returns

## Summary

This review covers three questions. Do inventory reports move oil prices? Does the shape of the futures curve reflect storage, and does it predict returns? And do technical signals work, alone or combined with fundamentals?

The short answers, with strength of evidence:

- Inventory reports move prices fast, and the move comes from the surprise, not the raw number. The evidence is fairly good, but it is about minutes and hours, not weeks.
- Inventories and the shape of the curve are strongly linked. Low stocks go with backwardation. This is the best-supported link in the whole literature.
- Trend-following and momentum have some support across many commodities. Simple technical rules on a single market look weak once you correct for data snooping.
- I found no rigorous study that combines inventory data with technical rules on crude oil. That is a gap, and it is part of why your project is worth doing.

An honest note on my sources. For most papers I could read only the abstract or a summary, not the full text. So I report what the abstracts say, and I mark where the evidence is thin. Before you quote any number in your own write-up, check it in the original paper.

How I rate source strength:

- **Strong:** peer-reviewed in a leading economics or finance journal, and I read the abstract or the paper itself.
- **Moderate:** peer-reviewed in a specialist journal, or an official agency statement.
- **Weak:** working papers, practitioner blogs, news stories, or a secondary summary of a paper I could not read.

## 1. Do EIA inventory releases move prices?

### What EIA itself says

EIA's own explanatory notes say the weekly data "are closely watched by market analysts and are sometimes attributed to movements in both spot and futures prices on the day the data are released." This is an agency statement and not evidence. Rating: moderate, and descriptive only.

### The academic evidence

**Halova, Kurov and Kucher (2014), Journal of Futures Markets.** They study how oil and natural gas inventory announcements affect energy futures prices. Their key point is about measurement. Earlier studies measured the "surprise" with error, which biased the effect toward zero. After correcting for that, they find that energy prices respond more strongly to unexpected inventory changes than earlier work showed. A Bank of Canada working paper summarises the direction: higher than expected inventories lead to lower prices in the minutes after release, and lower than expected inventories lead to higher prices. Rating: moderate to strong. I read the abstract and a working-paper version.

**Bu (2014), Energy Economics.** Bu finds that inventory information shocks, and not the raw inventory changes, push crude returns down on the day EIA publishes. Inventory shocks showed no effect on daily volatility. The effect weakens in periods of rapid price growth and vanishes in steep price declines. Rating: moderate. The regime detail comes from a secondary summary of the abstract.

**Bjursell, Gentle and Wang (2015), Energy Economics.** They look at price jumps in intraday data. Days with large volatility often coincide with jumps, and those jumps often fall on inventory announcement dates. Volatility and trading volume are higher on announcement days with a jump than on those without. Rating: moderate.

**Linn and Zhu (2004), Journal of Futures Markets.** This is about natural gas, not oil. The weekly gas storage report produced extra volatility at the time of release and for about 30 minutes afterward. The authors argue the lesson applies to public news in energy futures generally. Rating: moderate, and it is a different commodity.

### What this means

Three points stand out.

First, the surprise is what matters. A surprise is the actual number minus what the market expected. If analysts expect a draw of 2 million barrels and the report shows a build of 1 million, that is a bearish surprise of 3 million barrels. A build that was fully expected moves little.

Second, the reaction is quick. The studies above measure minutes or the release day. If the market absorbs the news in minutes, then a signal that waits for the next day's close has very little left to capture. That is a strong prior for a null result in your weekly test.

Third, there is a measurement problem for you. The surprise in these papers uses analyst survey forecasts. Those are paid data and you do not have them. Your plan uses deviation from a seasonal norm instead. That is a different thing. It measures how unusual the number is, not how much it differed from what the market expected. Halova and co-authors show that a noisy surprise measure weakens the estimated effect. So expect your measure to understate any true relationship, and say so in your results.

### Where findings conflict

Bu finds no effect on daily volatility, but Bjursell and co-authors find jumps and higher volatility on announcement days. My reading, which is not from either paper, is that they measure different things. One uses daily data, the other uses intraday jumps. Daily data can hide a spike that fades within hours. So there is no real contradiction, but it shows that the sampling frequency changes the answer.

News stories on weekly reports often say the price reaction was muted or reversed. This is anecdote and not evidence. I mention it only because it fits the idea that price moves depend on the surprise, not the headline.

## 2. Storage theory and the term structure

**Fama and French (1987), Journal of Business.** The classic paper. The basis, which is the gap between futures and spot, depends on interest rates, storage costs and convenience yields. They find that futures prices have forecasting power for 10 of 21 commodities, and time-varying expected premiums for five. Another summary says forecast power was stronger for crops and animal products than for metals. Rating: strong, but I read only the abstract and a summary. Oil is not singled out in what I read.

**Gorton, Hayashi and Rouwenhorst (2013), Review of Finance.** They use 31 commodities and physical inventory data from 1971 to 2010. They find that the basis, past futures returns and spot returns all reflect the state of inventories, and carry information about risk premiums. Low inventory goes with backwardation. The convenience yield is a decreasing, nonlinear function of inventories. They also find no support for the hedging-pressure explanation, which says that risk premiums depend on the positions of hedgers and speculators. The NBER working-paper version adds that the excess returns of momentum and backwardation strategies come partly from selecting commodities that have low inventories. Rating: strong. I read the abstract and summary of the working paper version.

**Fuertes, Miffre and Rallis (2010), Journal of Banking and Finance.** They combine momentum with term-structure signals in commodity futures. Their double-sort strategy reports an abnormal return of 21.02 percent. I saw this figure only in a library record, and I did not check the sample period or the costs. Treat it as a headline claim and not a number to expect. Rating: moderate.

### What this means

This is the most solid part of the literature, and it fits your project neatly. If inventories drive the curve, then your balance indicator and the CL1 minus CL2 spread should be related. That relationship should be stronger when stocks are low. It is the kind of result you can check directly in your data, and it does not depend on predicting returns.

The hedging-pressure finding matters too. It suggests that your plan to add CFTC positioning data may not add forecasting power. That is a prediction you can test, and a null result would agree with the literature.

### Where findings conflict

Gorton and co-authors reject hedging pressure. Moskowitz, Ooi and Pedersen, next section, use positions data and find that speculators profit from momentum at hedgers' expense. These do not exactly contradict each other, since one is about risk premiums and the other about who profits from a trend. But positioning evidence is mixed, and you should not assume it works.

## 3. What drives oil prices in general

**Kilian (2009), American Economic Review.** Kilian splits oil price shocks into three kinds: oil supply shocks, shocks to global demand for industrial commodities, and demand shocks specific to the oil market, such as precautionary demand. He finds that oil price shocks have mostly been driven by global demand and precautionary demand, and that supply disruptions play a smaller role. Rating: strong, and read from the abstract and discussions.

**Singleton (2014), Management Science.** Singleton finds economically and statistically significant effects of investor flows on oil futures prices in the 2008 boom and bust. The largest effects came from growth in index positions and from managed-money spread positions. He argues that information problems and speculation may push prices away from fundamental values. The abstract-level summary says the paper shows flows mattered, but does not measure how much they changed the price level. Rating: strong journal, and I read a summary only.

### What this means

US weekly inventories are one slice of a global market. Kilian's result says that global demand and expectations often dominate. Singleton's result says that flows can also matter. So a fundamental indicator built only from US data will explain only part of price moves. A weak result would not mean the physical market does not matter. It could mean the US weekly data is too narrow. Say so in your limitations.

## 4. Technical signals

**Moskowitz, Ooi and Pedersen (2012), Journal of Financial Economics.** They document "time series momentum" in 58 liquid futures, including commodities. Returns tend to continue for one to 12 months and partly reverse at longer horizons. A diversified portfolio across assets earned substantial abnormal returns. They also find that speculators profit from this at the expense of hedgers. Rating: strong. Note the horizon: months, not weeks, and across many markets, not one.

**Miffre and Rallis (2007), Journal of Banking and Finance.** They test 56 momentum and contrarian strategies on commodity futures. They find 13 momentum strategies profitable at horizons of 1 to 12 months, and contrarian strategies not profitable. The profits track whether markets are in backwardation or contango. Rating: moderate to strong.

**Szakmary, Shen and Sharma (2010), Journal of Banking and Finance.** They re-examine trend-following rules on 28 commodity futures markets over 48 years. I confirmed the paper exists and its scope, but I could not read its results. One website claiming to replicate it gave specific numbers, but I did not trust it, so I report none. Rating: unknown until you read it.

**Marshall, Cahan and Cahan (2008), Journal of Banking and Finance.** They test 7,846 trading rules from five families on 15 commodity futures. The best rule for each commodity makes significant profits. But after adjusting for data snooping, reliable profits remain for only 1 of the 15. This is from a secondary summary and not the paper. Data snooping means that if you try thousands of rules, some will look good by chance. Rating: moderate, pending a check of the original.

I also saw a 2024 article in the International Journal of Energy Economics and Policy on moving-average and rate-of-change rules for WTI. The summary I saw claimed these beat buy and hold. I could not verify it. Rating: weak.

### What this means

The evidence has a pattern. Momentum across many commodities, over months, has support. A single technical rule on a single market, after correcting for snooping, looks weak. Your project tests moving averages and RSI on one market, so it sits on the weaker side. Your rule to record every parameter and count every variation tried is exactly what this literature says you need.

### Where findings conflict

Moskowitz and Miffre find that trends pay. Marshall and co-authors find that single-market rules do not survive snooping tests. The differences are the horizon (months or days), the breadth (many markets or one), and the testing method. These can all be true at once. My expectation is that you will fall on the weaker side.

## 5. Combining fundamental and technical signals

This is the thinnest area. I found no rigorous study that tests EIA inventory signals together with technical rules for crude oil.

What I did find:

- Fuertes, Miffre and Rallis combine momentum, a price signal, with the term structure, a signal tied to storage. Their reported result is better than either alone. But this uses the curve, not inventory data, and it is a portfolio of many commodities.
- Gorton and co-authors find that part of momentum's return comes from picking low-inventory commodities. So fundamentals and momentum overlap. A combined signal may add less than you hope, because the two can carry the same information.
- A book chapter I saw says that using fundamental data for trading signals is "considerably harder," and calls the mixed approach "quantamental." This is a framing, not a test.
- Practitioner pieces, such as a NinjaTrader article, give examples of blending the two, such as falling inventories reinforcing a technical pattern. They are illustrations only. Rating: weak.

So your conditional test, which asks whether technical signals are more accurate when the fundamental signal agrees, has little direct precedent. That is fine for a learning project, but it also means you have no benchmark. Report it as exploratory.

## 6. What results to expect

These are my expectations, based on the evidence above. They are judgments, not facts. Compare your results to them, and treat a surprise in either direction with suspicion before you celebrate it.

**Curve and inventories.** Expect a clear negative relationship: low stocks relative to the seasonal norm go with a higher CL1 minus CL2 spread, meaning backwardation. Expect it to be stronger when stocks are low. This is the most likely to show up. If you do not see it, check your data first.

**Inventory change and price, at the release.** Expect surprises to move prices in the opposite direction: a bigger build than expected goes with a lower price. Expect the move to be small and to occur within hours. With only daily prices and a seasonal-norm proxy for the surprise, expect a weak signal.

**Inventory signal and next-week returns.** Expect close to nothing. If the market prices news in minutes, a signal known on Wednesday has little to say about next week. A small effect would be interesting. A large one should make you check for look-ahead bias.

**Technical signals.** Expect small and unstable results after transaction costs and out-of-sample testing. Trend rules may show something in a few periods, such as the 2014 to 2015 decline, and fail in others.

**Combined signals.** Expect no clear gain over the best single approach. Agreement filters reduce the number of trades, which makes results noisier.

**Positioning data.** Expect little forecasting power from CFTC positions, in line with Gorton and co-authors.

### How much can your data detect?

A quick calculation helps set expectations. I computed Friday-to-Friday log changes of EIA's CL1 series from 2010 to April 2024. This is rough, since it ignores roll effects. There are about 743 weekly returns, and their standard deviation is about 5.1 percent. That gives a standard error of the average weekly return of about 0.19 percent, or roughly 10 percent a year.

So a strategy would need to earn more than about 0.4 percent per week on average to look clearly different from zero. That is about 20 percent a year. Few real strategies do that.

For directional accuracy, the same logic applies. With 800 weeks, an accuracy within about 3.5 percentage points of 50 percent is indistinguishable from luck. With a 30 percent out-of-sample slice, about 240 weeks, that margin widens to about 6 points. So a result like 53 percent accuracy says almost nothing. Plan to report confidence intervals, not just point values.

## Implications for this project

Expect the strongest result to come from the link between inventories and the futures curve, and expect weaker results for prediction. A null or weak predictive result would not be a failure. It would agree with the main findings, which say prices react to surprises within minutes.

Build your measures with their limits in mind. Your seasonal-norm deviation is a proxy for the surprise, and a noisy proxy understates effects. State that. Treat the combined test as exploratory, since I found no precedent for it. Record every variation you try, because the snooping literature shows how easily a good-looking rule appears by chance. And report confidence intervals, because your sample is too small to separate small effects from luck.

Finally, check the original papers before you quote their numbers. I mostly saw abstracts and summaries.

## Sources

- EIA, WPSR Appendix B, explanatory notes: https://www.eia.gov/petroleum/supply/weekly/pdf/appendixb.pdf
- Halova, Kurov and Kucher, "Noisy Inventory Announcements and Energy Prices," Journal of Futures Markets, 2014 (record): https://ideas.repec.org/a/wly/jfutmk/v34y2014i10p911-933.html
- Halova, Kurov and Kucher, working-paper version: https://www.skidmore.edu/economics/documents/NoisyInventoryAnnouncementsAndEnergyPrices.pdf
- Bank of Canada staff working paper that summarises the direction of the effect: https://www.bankofcanada.ca/wp-content/uploads/2020/03/swp2020-8.pdf
- Bu, "Effect of inventory announcements on crude oil price volatility," Energy Economics, 2014: https://ideas.repec.org/a/eee/eneeco/v46y2014icp485-494.html
- Bjursell, Gentle and Wang, "Inventory announcements, jump dynamics, volatility and trading volume in U.S. energy futures markets," Energy Economics, 2015: https://ideas.repec.org/a/eee/eneeco/v48y2015icp336-349.html
- Linn and Zhu, "Natural gas prices and the gas storage report," Journal of Futures Markets, 2004: https://ideas.repec.org/a/wly/jfutmk/v24y2004i3p283-313.html
- Fama and French, "Commodity Futures Prices: Some Evidence on Forecast Power, Premiums, and the Theory of Storage," Journal of Business, 1987: https://ideas.repec.org/a/ucp/jnlbus/v60y1987i1p55-73.html
- Gorton, Hayashi and Rouwenhorst, "The Fundamentals of Commodity Futures Returns," Review of Finance, 2013 (NBER version): https://www.nber.org/papers/w13249
- Fuertes, Miffre and Rallis, "Tactical allocation in commodity futures markets: combining momentum and term structure signals," Journal of Banking and Finance, 2010: https://openaccess.city.ac.uk/id/eprint/6416/
- Kilian, "Not All Oil Price Shocks Are Alike," American Economic Review, 2009: https://econpapers.repec.org/RePEc:aea:aecrev:v:99:y:2009:i:3:p:1053-69
- Singleton, "Investor Flows and the 2008 Boom/Bust in Oil Prices," Management Science, 2014: https://econpapers.repec.org/RePEc:inm:ormnsc:v:60:y:2014:i:2:p:300-318
- Moskowitz, Ooi and Pedersen, "Time series momentum," Journal of Financial Economics, 2012: https://papers.ssrn.com/abstract=2089463
- Miffre and Rallis, "Momentum strategies in commodity futures markets," Journal of Banking and Finance, 2007 (summary): https://climateinstitute.edhec.edu/publications/momentum-strategies-commodity-futures-markets
- Szakmary, Shen and Sharma, "Trend-following trading strategies in commodity futures: A re-examination," Journal of Banking and Finance, 2010 (record only): https://ideas.repec.org/a/eee/jbfina/v34y2010i2p409-426.html
- Marshall, Cahan and Cahan, "Can commodity futures be profitably traded with quantitative market timing strategies?" Journal of Banking and Finance, 2008 (record): https://ideas.repec.org/a/eee/jbfina/v32y2008i9p1810-1819.html
- CXO Advisory summary of Marshall, Cahan and Cahan (the source of the 7,846 rules and 1 of 15 result): https://www.cxoadvisory.com/technical-trading/does-technical-trading-work-with-commodity-futures/
- International Journal of Energy Economics and Policy, 2024, moving-average rules on WTI (not verified): https://doaj.org/article/9c62bb86667d4b938977de8c1a6cadce
- Springer chapter on "quantamental" signals (framing only): https://doi.org/10.1007/978-3-031-36151-7_6
- NinjaTrader, "How to Blend Technical and Fundamental Analysis in Futures Trading" (practitioner illustration): https://ninjatrader.com/Futures/Blogs/How-to-Blend-Technical-and-Fundamental-Analysis-in-Futures-Trading
