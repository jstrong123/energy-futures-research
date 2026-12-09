# WTI futures, the term structure, and the April 2020 event

## Summary

This primer explains how the WTI crude oil futures contract works and why its price curve has a shape. It then tells the story of April 2020, when the front-month price went negative. It ends with the common ways to build a continuous price series, so you can choose a roll rule.

Key points:

- A WTI futures contract (ticker CL) is for physical oil, delivered at Cushing, Oklahoma. That link to a real place is what ties futures prices to the physical market.
- The price curve across months is called the term structure. Its shape reflects storage, and storage depends on inventories. This is the main bridge between your fundamental data and your futures data.
- On 20 April 2020 the May contract settled at minus 37.63 dollars. That day breaks log returns, so you need a deliberate rule.
- Every continuous series has to answer one question: what do you do on the day the front contract is replaced? There is no perfect answer. Each choice has a cost.

One note on sourcing. Basic definitions, such as what contango means, are standard textbook material and I have not cited each one. Specific facts, such as dates, prices and rules, are sourced and listed at the end. Where I could not verify something, I say so.

## 1. What a futures contract is

A futures contract is an agreement to buy or sell something at a set price on a set future date. The price is agreed today. The exchange guarantees both sides. Each day the contract is "marked to market," meaning gains and losses are settled in cash. The official end-of-day price is called the settlement price.

The WTI contract is traded on the New York Mercantile Exchange (NYMEX), which is part of CME Group. According to the US Commodity Futures Trading Commission (CFTC), one contract is for 1,000 barrels of physically deliverable crude oil that meets set quality standards. Delivery happens at Cushing, Oklahoma.

Most traders never take delivery. They close their position before the contract ends. The CFTC notes that traders who do not intend to make or take delivery "were expected to close out of their positions" by the last trading day.

Open interest is the number of contracts still open, meaning not yet closed or delivered. It is a measure of how much money is committed to a contract. It is different from volume, which counts contracts traded in a day.

## 2. Expiry rules

The CL contract trades for each calendar month. A contract is named for its delivery month, but it stops trading in the month before.

The rule, as quoted by the CFTC from the CME contract specifications: trading ends "three business days prior to the 25th calendar day of the month prior to the contract month, unless the 25th calendar day is not a business day, in which case trading terminates four business days prior."

For example, the May 2020 contract was the contract month of May. It stopped trading on 21 April 2020.

I could not read CME's own contract page, because CME blocked my automated request. I got the rule from the CFTC report, which cites the CME page in a footnote. Before you hard-code expiry dates, check the rule against CME's current contract specifications. Holidays matter here. The exchange holiday calendar is not the same as the US federal holiday calendar. For example, Good Friday is an exchange holiday but not a federal one. I know this from general knowledge and did not find a source in this research, so check it.

Two practical points:

- Contracts expire around the 20th of each month. So the "front month" changes about once a month, mid-month.
- The days just before expiry can behave oddly. Fewer traders remain, and those who hold physical-delivery obligations must act. April 2020 is the extreme example.

## 3. The term structure

At any moment, there is a price for each future delivery month. The first contract is the front month. EIA labels these CL1, CL2, CL3 and so on. The pattern of prices across months is the term structure, or the futures curve.

There are two basic shapes.

**Contango** means later contracts cost more than earlier ones. So CL1 is below CL2. The market is paying a premium for later delivery. This usually means oil is plentiful today.

**Backwardation** means later contracts cost less. So CL1 is above CL2. The market is paying a premium for oil now. This usually means oil is scarce today.

### Why the curve has a shape: storage

The theory of storage explains the shape. Oil can be stored, but storing it costs money: tank rent, financing, insurance. If the futures price for later delivery is high enough, a trader can buy oil now, store it, and sell it forward at a profit. That limits how far the curve can rise. In contango, the gap between months is roughly capped by the cost of storing.

Backwardation has no such cap, because you cannot store oil backwards in time. When stocks are low, owning oil today is valuable. Refiners need it to keep running. Economists call this value the convenience yield. It is the benefit of having oil on hand rather than a promise of oil later.

The research supports this. Gorton, Hayashi and Rouwenhorst studied 31 commodities from 1971 to 2010. They found that low inventory is associated with backwardation, and that the convenience yield is a decreasing, nonlinear function of inventories. The word nonlinear matters: the effect of a given inventory change is bigger when stocks are already low.

This is the main bridge in your project. Fundamentals, such as inventories, should show up in the shape of the curve. If they do, the term structure is a market-based reading of the physical balance. It lets you ask a good question: does the futures curve already know what the weekly inventory report says?

### Calendar spreads

A calendar spread is the price difference between two contract months. Buying one month and selling another is called a spread trade. The spread CL1 minus CL2 is a simple measure of curve shape. Negative means contango. Positive means backwardation.

The CFTC report gives a real example. On 17 April 2020 the May-June spread closed at minus 6.76 dollars. A spread trader cares about this gap and not the level of either contract.

For your data, define the spread consistently. I suggest CL1 minus CL2, in dollars per barrel, and also as a percentage of CL1 when the price is positive.

### Roll yield

Suppose you hold futures month after month, and the curve is in backwardation. Each month you sell the expiring contract and buy the next one. In backwardation the next contract is cheaper than the one you are leaving. A futures price tends to drift toward the spot price as expiry nears. So if nothing else changes, the cheaper contract you bought should rise toward spot. That gain is called the roll yield, and it is positive in backwardation. In contango it is negative, and holding costs you. The next file covers research that links roll yield to returns.

## 4. Cushing and storage

Cushing is a small town with a very large collection of oil tanks. It is the delivery point for WTI. The CFTC report, citing EIA, says Cushing has 75.8 million barrels of storage capacity. That is about 44 percent of crude working storage in the Midwest region, and about 11 percent of all US commercial crude storage.

So Cushing is small compared with the whole country. But it is the place where the futures contract meets physical oil. If Cushing is nearly full, anyone who must take delivery has nowhere to put the oil. The futures price can then fall sharply. If Cushing is nearly empty, the opposite pressure appears.

That is why I added a Cushing stocks series (W_EPC0_SAX_YCUOK_MBBL) to the verified list. It is a more direct link to the CL contract than the national stock figure. A good test for your project: does Cushing stock level, or its fill percentage, explain the front spread better than national stocks?

## 5. April 2020

### What happened

In early 2020 the world oil market was already oversupplied. Then COVID-19 cut demand sharply. The CFTC report calls this "an unprecedented reduction in demand." Oil stocks rose quickly. The CFTC says US crude stocks rose by 15.8 million barrels per week over four weeks, ending 17 April, and were just 17 million barrels short of the all-time peak. Cushing went from about 50 percent full in mid-March to about 76 percent full by 17 April.

Meanwhile the May contract held a lot of open interest. It peaked at 634,727 contracts on 2 April. The CFTC says that the previous 12-month average peak for expiring contracts was around 430,000. By the start of trading on 20 April, open interest had fallen to 108,593 contracts. That was still about 69 percent above the trailing average for the penultimate day, which means the day before the last day.

On Monday 20 April, the May contract was the penultimate day of trading. Under NYMEX rules the June contract had become the "active" month two business days earlier. So the May contract settled using a method based on calendar spread trades. The settlement was based on the spread between May and June. That spread went from minus 6.76 dollars at the previous close to minus 58.06 dollars.

The May contract traded below zero for the first time since the contract began in 1983. It reached an intraday low of minus 40.32 dollars. It settled at minus 37.63 dollars. All other months settled at positive prices.

The next day, 21 April, was the last trading day. The May contract settled at plus 10.01 dollars. The spread had returned to minus 1.56 dollars.

You can see all of this in your own data. EIA's CL1 series shows 18.27 on 17 April, minus 37.63 on 20 April, and 10.01 on 21 April. EIA's CL2 series, which was the June contract, shows 25.03, 20.43 and 11.57 on those same days. I read these values from EIA's series pages.

The figure april_2020_cl1_cl2.png shows both lines from March to May 2020. They move together until mid-April. Then the front month plunges alone to about minus 38 dollars on 20 April and snaps back the next day. The second month dips much less.

### What caused it

The CFTC published an interim staff report in November 2020. It does not give a root cause. It says it "does not identify the root cause(s) of any price movement" and does not analyze whether any trader acted improperly. A commissioner criticised the report as incomplete, and I found no final report. So I cannot tell you a verified single cause.

What is well supported is the setting: a demand collapse, nearly full storage at Cushing, a physically delivered contract, very high open interest, and a contract about to expire. Holders who could not take delivery had to sell, and buyers were scarce.

### The lesson for your data

Two lessons. First, the front-month price is not always the "price of oil." Near expiry it can reflect delivery logistics more than the broad market. Second, a price can go below zero, and many standard formulas assume it cannot.

### How people handle negative prices

I found no systematic academic survey of this. What I found was derivatives-industry coverage. So treat what follows as a list of options seen in practice, not a research consensus.

- **Change the model.** The CME and ICE moved their oil options pricing from the standard lognormal model to the Bachelier model, which allows negative prices. This was reported as temporary, until about August 2020. This is for pricing options. It is not about return series.
- **Shift the prices.** Some risk practitioners add a constant to all prices so none is negative, then take logs. The shift should be at least as large as the most negative price seen. The drawback is that the size of a log return now depends on the shift you chose.
- **Remove the data.** Some quants took the negative-price data out of their models and treated it as outliers.

For return calculations, the practical options are:

1. **Drop and flag.** Set the log return to missing on any day where the price or the previous price is zero or negative. Keep a flag column. Simple, but it removes the biggest move in the sample.
2. **Use dollar changes instead.** Price change in dollars is defined for negative prices. But dollar changes are not comparable across years, since the price level varies from 20 to 120 dollars.
3. **Use a different contract that stayed positive.** On 20 April the June contract was never negative. A same-contract return for June from 17 to 20 April is a drop from 25.03 to 20.43, about minus 18 percent in simple terms. This is the economically cleanest choice, but it needs a roll rule that moves to June earlier.
4. **Shift and log.** Described above. It is the least transparent.

An important point about your weekly design. Your master dataset is weekly. The Friday before, 17 April, and the Friday after, 24 April, are both positive. The CL1 price was 18.27 and then 16.94. So a weekly return on CL1 never touches a negative price. But that return compares the May contract with the June contract, because CL1 switched contracts in between. That is a roll problem, and the next section covers it.

My recommendation, which is a judgment: choose the roll rule in section 6 so that your series is already on the next contract before 20 April 2020. Then no daily price in your return series is negative. Keep the raw negative price in the dataset, with a flag column for 2020-04-20 and 2020-04-21, and mention it in METHODOLOGY.md. That follows your rule to flag the event and not hide it.

## 6. Continuous series and roll conventions

A single futures contract lasts only a few months. To make a long price history, you stitch contracts together. The stitching rule is the roll convention. Different rules give different return series, so this is not a detail.

The core problem: when you switch from the expiring contract to the next one, the two prices differ by the calendar spread. If you just join the two price lists, you create a fake jump on the switch day. In contango the jump is up. In backwardation it is down. Over many years these fake jumps add up and change the average return.

Here are the common approaches. Only the first has a source I read directly. The rest are standard practice that I describe from general knowledge, so check them against a source before citing them.

**1. Nearest contract until expiry (this is how EIA's CL1 works).** CL1 is always the contract closest to expiry. It is simple and needs no extra data. But it has the fake jump on every switch, and it holds the contract during the strange last days before expiry.

**2. Roll a fixed number of days before expiry.** For example, move to the next contract five trading days before the front contract's last day. This avoids the final days and is easy to explain. The cost is that your choice of the number is arbitrary, and you should record it.

**3. Roll by volume or open interest.** Switch when the next contract has more volume or open interest than the current one. This follows where the market actually trades. It needs per-contract volume or open interest, which your free data does not have. This is the same limit your notes already record.

**4. Index-style gradual roll.** The S&P GSCI commodity index rolls once a month, over the fifth to ninth business days of the month. Each day it moves 20 percent of the position to the next contract. So the roll is spread over five days. This is how a real index fund trades.

Mou argues that this predictable schedule can be front-run by other traders. The paper, "Limits to arbitrage and commodity index investment: front-running the Goldman roll," estimates that the price impact cost index investors about 3.6 percent a year in return. I read only the abstract, and the estimate is the paper's own. It shows that the roll is not just bookkeeping. Large investors move prices when they roll.

**5. Back-adjusting.** After stitching, you adjust all older prices so the switch has no gap. You can adjust by differences (add or subtract the gap) or by ratios (multiply by the price ratio). Difference adjustment keeps dollar moves but can make old prices negative. Ratio adjustment keeps percentage returns but changes dollar levels. I did not find a source for this. It is a known technique, and you should treat my description as unverified.

**6. Same-contract returns without stitching.** Do not build one long price. Instead, compute each day's return from a single contract: today's price of the contract versus yesterday's price of that same contract. On the switch day, the new front contract was yesterday's CL2. So the return is today's CL1 divided by yesterday's CL2, minus one. With your Databento data you have every contract, so you can follow the contract you hold directly. It removes the fake jump, and it needs no back-adjusting. I find this the simplest and most honest option for your data.

### Trade-offs in short

- The simplest options (1 and 2) are easy to explain but leave some distortion.
- Options 3 and 4 follow how the market trades, but need extra data or complex logic.
- Option 6 gives clean returns using the data you have, and it reflects the return an investor would earn by holding a contract.

### Which roll fits this project

Your project asks how physical-market information moves futures prices. So the main need is clean daily returns, not an exact copy of any index. Option 6 plus a fixed rule for when CL1 switches seems a good fit.

I suggest this for the rule in METHODOLOGY.md section 5, as a draft for you to decide:

- Hold the front contract until five trading days before its last trading day, then hold the next contract.
- Compute the expiry date from the CME rule in section 2, and check your list against CME's published expiry calendar.
- Between the roll date and expiry, hold the contract in the CL2 column. After expiry, that same contract appears in the CL1 column. So you need the expiry dates to know which column to read. Compute each day's return on the one contract you hold.
- Record that five days was chosen in advance and not tuned. Test one other value, such as three or seven days, only as a robustness check, and say so.

The number five is my suggestion and not from a source. I chose it to stay well clear of the final days. The Goldman-style window ends about a week before expiry, by my own rough count, and I did not verify that. If you want a number tied to a source, say so and I can align it to the S&P GSCI window instead.

Data note: you now use Databento, which has every contract from June 2010. So you can track the held contract directly, and you do not depend on EIA's CL1 and CL2 columns. EIA's RCLC1 to RCLC4 are only a cross-check over June 2010 to April 2024.

## Implications for this project

Think of the futures curve as the market's version of your balance indicator. Low inventories should bring backwardation, and high inventories should bring contango. So the term structure is both a second signal and a test of the first. Use the CL1 minus CL2 spread as the main curve measure. Add Cushing stocks as a delivery-point variable.

For the roll, use same-contract returns with a fixed, pre-declared roll point before expiry. Avoid the final days before expiry. Flag 20 and 21 April 2020 and keep the raw prices. Because the roll rule moves you to the June contract early, no return in your series needs the negative price. Check by assertion that no price used in a log return is zero or negative.

The limits: I could not read CME's contract page. Verify the expiry rule and holiday calendar before coding them. Databento's definition data should also give expiry dates, so compare the two. State in your results that April 2020 was handled by choice, and say what the choice was.

## Sources

- CFTC, Interim Staff Report on trading in NYMEX WTI crude oil futures, 23 November 2020: https://cftc.gov/media/5296/InterimStaffReportNYMEX_WTICrudeOil/download
- CFTC press release on the report: https://www.cftc.gov/PressRoom/PressReleases/8315-20
- CFTC Commissioner Berkovitz's statement on the report: https://www.cftc.gov/PressRoom/SpeechesTestimony/berkovitzstatement112320
- CME WTI contract specifications (could not be read directly; cited through the CFTC report): https://www.cmegroup.com/markets/energy/crude-oil/light-sweet-crude.contractSpecs.html
- EIA futures series pages (CL1 and CL2 values): https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=RCLC1&f=D and https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=RCLC2&f=D
- EIA Cushing stocks series: https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=W_EPC0_SAX_YCUOK_MBBL&f=W
- Gorton, Hayashi and Rouwenhorst, "The Fundamentals of Commodity Futures Returns," Review of Finance, 2013 (NBER working paper version): https://www.nber.org/papers/w13249
- Mou, "Limits to Arbitrage and Commodity Index Investment: Front-Running the Goldman Roll," 2010 (abstract only): https://papers.ssrn.com/abstract=1716841
- S&P Dow Jones Indices, S&P GSCI methodology (roll over the fifth to ninth business days): https://spglobal.com/spdji/kr/documents/methodologies/methodology-sp-gsci.pdf
- Goldman Sachs, GSCI roll period page: https://www.goldmansachs.com/what-we-do/FICC-and-equities/business-groups/sts-folder/gsci/roll-period.html
- Risk.net, "A positive response to negative oil prices" (practitioner view; seen through search summary): https://www.risk.net/our-take/7554011/a-positive-response-to-negative-oil-prices
- arXiv, "A Black-Scholes user's guide to the Bachelier model" (background on the model choice; I did not read it in full): https://arxiv.org/pdf/2104.08686
