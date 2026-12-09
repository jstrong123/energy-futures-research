# Guide to the Weekly Petroleum Status Report data

## Summary

This guide covers the weekly US oil data your project is built on. It checks every series ID in config.py, explains the units, and explains how the data is collected. It also covers the revision policy and release timing, and how the crude oil balance and "products supplied" work.

Five findings matter most:

1. All ten weekly series IDs in config.py are correct. All four futures IDs are also correct. Nothing needed fixing.
2. EIA's daily futures series (CL1 to CL4) stop on 5 April 2024. This changed the plan: you now use Databento for the curve, and EIA only as a cross-check. It is covered in section 2.
3. The weekly data is almost never revised. That helps you, but the production figure is a model forecast, not a measurement.
4. EIA's series pages give the week-ending date, not the release time (confirm on your first API call). You must build the release calendar yourself. Section 6 shows how.
5. "Products supplied" is a calculated figure, not a count of what people burned. It is noisy week to week.

Abbreviations used here: EIA is the US Energy Information Administration. WPSR is the Weekly Petroleum Status Report. SPR is the Strategic Petroleum Reserve. PSM is the Petroleum Supply Monthly. STEO is the Short-Term Energy Outlook. b/d means barrels per day. ET means US Eastern Time.

## 1. What the WPSR is

The WPSR is EIA's weekly snapshot of US oil supply and stocks. Traders watch it closely. EIA's own notes say the data is "closely watched by market analysts" and is "sometimes attributed to movements in both spot and futures prices on the day the data are released."

For this project it is the main source of "physical market" data. Stocks, imports, exports, refinery activity and implied demand all come from it.

## 2. Series ID check

I checked each ID by opening EIA's own page for that series and reading its title and units. I did not call the API, because the repo has no API key yet (only .env.example). So the IDs are confirmed on EIA's website. Your first API call should confirm they match there too.

Weekly series, all correct:

- WCESTUS1: US ending stocks excluding SPR of crude oil. Thousand barrels.
- WCSSTUS1: US ending stocks of crude oil in the SPR. Thousand barrels.
- WCRFPUS2: US field production of crude oil. Thousand b/d.
- WCRIMUS2: US imports of crude oil. Thousand b/d.
- WCREXUS2: US exports of crude oil. Thousand b/d.
- WPULEUS3: US percent utilization of refinery operable capacity. Percent.
- WCRRIUS2: US refiner net input of crude oil. Thousand b/d.
- WGTSTUS1: US ending stocks of total gasoline. Thousand barrels.
- WDISTUS1: US ending stocks of distillate fuel oil. Thousand barrels.
- WRPUPUS2: US product supplied of petroleum products. Thousand b/d.

Futures series, IDs correct:

- RCLC1, RCLC2, RCLC3, RCLC4: Cushing, OK crude oil future contract 1 to 4. Dollars per barrel. These are NYMEX settlement prices.

One small caution. The title of WCRIMUS2 does not say whether it includes SPR imports. EIA also publishes a separate series, WCEIMUS2, titled "Commercial Crude Oil Imports Excluding SPR". So WCRIMUS2 is probably the total including SPR imports. That is my inference from the titles, not something EIA states. It matters little because SPR imports are small, but note it when you compute net imports.

### The big problem: futures data stops in April 2024

EIA's futures page carries this note: "Futures prices after April 5, 2024, are not available." I confirmed that the RCLC1 history ends in the week of 1 to 5 April 2024. I did not find EIA's reason, so I will not guess at one.

What this means for you (updated after you chose Databento):

- The EIA futures series cover 2010 to April 2024 only. Your plan says history runs to the present, and today is December 2026. That leaves about two and a half years with no CL2, CL3 or CL4 from EIA.
- The EIA daily WTI spot price (RWTC) is still updating. I confirmed it runs to early December 2026. Spot is not the same as front-month futures, but the two track each other closely except near expiry.
- You decided to use Databento, which has per-contract settlement prices, volume and open interest from June 2010 to today. You build CL1 to CL4 yourself from it. Databento's first trading day is 7 June 2010. Your analysis starts later, on 3 August 2011, and the earlier prices serve as warm-up.
- EIA's RCLC1 to RCLC4 now serve as a cross-check. Compare them with your Databento-built CL1 to CL4 from June 2010 to April 2024. A mismatch points to a bug in your roll or ranking logic.
- Yahoo Finance's front-month series (CL=F) gives front-month price and volume only, not the curve. It is now an optional free cross-check.

This is recorded in config.py, DATA_SOURCES.md and METHODOLOGY.md.

### Extra series I verified

These may be useful, and I added them to config.py:

- WCRSTUS1: US ending stocks of crude oil, including SPR. Thousand barrels.
- W_EPC0_SAX_YCUOK_MBBL: Cushing, OK ending stocks excluding SPR of crude oil. Thousand barrels. Cushing is the delivery point for WTI futures, so this links the physical market to the contract directly. The next file explains why.
- WCRNTUS2: US net imports of crude oil. Thousand b/d. A cross-check for imports minus exports.

I could not find a weekly series ID for the crude oil "adjustment" term, which section 7 explains. Two guesses returned EIA error pages. You can calculate it instead, using the identity in section 7.

## 3. Units, and one trap

Stocks are in thousand barrels. They are levels, measured at one moment.

Flows are in thousand barrels per day. They are rates, averaged over the week.

The trap: you cannot subtract a stock change from a flow directly. A weekly stock change in thousand barrels equals the daily rate times seven days. So when you test the balance identity, multiply each flow by 7 first. Mixing the two is an easy mistake and it silently gives wrong answers.

Refinery utilization is a percent of operable capacity. Capacity changes slowly over time, so utilization can drift for reasons unrelated to demand.

Gasoline and distillate stocks are US totals. Distillate is mostly diesel and heating oil.

## 4. How the data is collected

This matters because it tells you how much to trust each series.

EIA surveys companies every week. The weekly sample is a "cut-off" sample. EIA ranks companies from largest to smallest and adds them until the sample covers about 90 percent of the volume reported in the monthly surveys. EIA's FAQ confirms the weekly survey "surveys the largest respondents only, covering around 90% of the latest monthly volume for each supply source." A 2022 EIA article says the weekly surveys collect data from about 1,200 respondents, chosen from more than 3,000 who report monthly.

The weekly reference period runs from 7:01 a.m. on Friday to 7:00 a.m. on the following Friday. Respondents must report by 5:00 p.m. on the Monday after. EIA says a clean data file is ready by close of business Tuesday. The report comes out Wednesday.

Two series are not surveyed weekly:

- **Crude production** is an estimate. EIA combines the latest STEO model forecast for the Lower 48 states and the Gulf of America with reported Alaska volumes. EIA says most of the uncertainty comes from the STEO forecast. Accuracy gets worse when production is rising or falling quickly. So weekly production is a model output, and it can be wrong at turning points.
- **Exports** come from US Customs and Border Protection data. Before 2016 EIA used older Census data, and its weekly estimates "underestimated total crude oil, petroleum, and biofuel exports by an average of 16%" in the first half of 2016. EIA changed method in August 2016. So export quality before and after 2016 differs. Your analysis starts in June 2010, so this affects it.

### Production rounding changed in November 2024

EIA's notes say that from the data for the week ending 15 November 2024, weekly crude production is rounded to the nearest 1,000 b/d. Before that, it was rounded to the nearest 100,000 b/d.

This has a direct effect on your work. Before November 2024, weekly production changed in steps of 100,000 b/d, and often did not change at all. After, it moves in small steps. If you compute weekly production change as a signal, the two periods behave very differently. A rule based on production change would be nearly silent for most of your history. Treat production change with care, or use a monthly figure.

## 5. Revisions

EIA's policy is clear. Its FAQ says: "Absent significant errors, omissions, or natural disasters, we never revise the data published in the WPSR." A 2022 article says: "we do not generally revise the WPSR data, which are intended to serve as a snapshot in time."

Instead, the monthly PSM is treated as the final word. EIA calls the monthly data "definitive" because it covers all respondents. The PSM comes out two months later.

Appendix B of the WPSR notes says EIA will publish a revised weekly figure "only if the revision is expected to substantively affect understanding of U.S. petroleum supplies," and then in the next regular release. The only revision notice currently on EIA's site is a text correction. A summary sentence said distillate stocks rose when they fell, and EIA stated the data tables were correct.

Two things to keep in mind:

1. **Production can be re-benchmarked.** The notes say weekly production "may be re-benchmarked" in weeks when the STEO is released, if it drifts from monthly survey data. So the production series can contain step changes that reflect a model update.
2. **I could not verify what the API stores.** I do not know if the API history holds the numbers as first published or later-corrected numbers. Given EIA's policy, the two should almost always be the same for stocks. But I cannot prove it. A safe habit is to save a dated copy of every weekly download from now on. Over time that builds your own record of what was known when.

Why this helps you: a series that is almost never revised is close to look-ahead-safe on its values. The remaining risk is timing, which is next.

## 6. Release timing and look-ahead safety

The standard release is Wednesday at 10:30 a.m. ET. EIA's schedule page lists exceptions for holiday weeks. For 2026, every listed exception moves the release to Thursday at 12:00 p.m. ET. The holidays are Martin Luther King Jr. Day, Presidents' Day, Memorial Day, Labor Day, Columbus Day and Veterans Day. For 2027, EIA lists the same pattern, plus Independence Day (data for the week ending 2 July 2027 is released on 8 July).

Be careful: I only verified the 2026 to 2028 schedule. I did not verify the release times for 2010 to 2025. Delays also happen for other reasons, such as system outages, and I found no complete list of those. So do not assume the Wednesday-or-Thursday rule held for every past week.

### How to get the true release date

The API returns the week-ending date, not the release time. I have not been able to confirm this by calling the API, so check your first response. EIA's pages show a "Release Date" for the whole report, but not for each past week.

The best source I found is the WPSR archive page at eia.gov/petroleum/supply/weekly/archive/. It links one report per release. The release date is part of each link. For example, the January 2026 report after Martin Luther King Jr. Day is filed under 2026_01_22, which is a Thursday. The archive page I read lists reports from 3 August 2011 to 2026. Links for 2010 dates, in the same URL pattern, returned errors, and the page has no earlier entries.

My recommendation:

1. Scrape the archive page links once, and build a table of release dates.
2. Save it as a sourced file in data/manual/, with the archive URL and the date you retrieved it. Your rules require a source for hand-built data, and a scraped table counts.
3. Match each week-ending Friday to the release date that follows it. Check by assertion: every release date is 5 to 6 days after the week-ending date, and almost all are Wednesdays.
4. Assume 10:30 a.m. ET on a Wednesday release and 12:00 p.m. ET on a holiday-delayed Thursday release, unless the archive shows otherwise. Mark this as an assumption.
5. Your analysis starts on 3 August 2011, the first release date in the archive page I read. You chose this so that every release date is verified. Do not guess earlier dates.

### Which price can you trade on?

The signal is known at 10:30 a.m. ET. The NYMEX settlement price is set at 2:30 p.m. ET (EIA's futures page describes the daily close as 2:30 p.m. from the trading floor). So the release-day settlement already contains part of the market's reaction.

My suggestion, which is a judgment and not a sourced fact: for a clean test, treat the signal as tradable at the next trading day's settlement. That is conservative. You can test the same-day settlement as a variant, but label it as optimistic.

## 7. The crude oil balance and the "adjustment"

EIA builds a supply and disposition balance for crude oil. Think of it as a bathtub. Water comes in, water goes out, and the level changes.

EIA states the identity as: "Domestic Production + Imports = Refinery Inputs + Exports + Stock Change."

Supply is production plus imports. Disposition, meaning where the oil goes, is refinery inputs plus exports plus the change in stocks. Stock change includes the SPR as well as commercial stocks.

Each item comes from a different source: surveys, a model, customs data. So they do not add up exactly. The gap is the "adjustment." EIA says it derives the adjustment as "the sum of disposition items minus the sum of supply items," and that it "reflects the combined uncertainty around each of the crude oil data elements." It used to be called "unaccounted-for crude oil." The WPSR notes call it "the balancing item between crude oil supply and disposition."

Size: EIA says that "typically, the adjustment is less than 2% of refinery crude oil inputs," and that a four-week or eight-week average is often smaller still.

Two further points, both from news and analyst coverage rather than EIA's own notes, so treat them with caution. First, the adjustment grew to record levels in 2023. One analyst quoted by a news outlet blamed crude blending, which inflates exports, and uncounted field condensate, which understates production. Second, EIA changed the definition of the adjustment in November 2023 to include transfers to crude supply. I saw the second point only in a search summary of EIA material, not on EIA's own page.

Why this matters for you: the adjustment is the error bar on your balance. If you compute "net balance = supply minus disposition" from the published parts, you get the adjustment back. A large adjustment week is a week where the physical picture is unclear. You could use the adjustment as a data-quality flag. You should not treat it as a signal.

## 8. What "products supplied" really measures

The WPSR defines product supplied through disappearance. For an individual product: production plus imports, minus stock change, minus exports. EIA's notes say the figure is "often called 'implied' demand because it is a measure of demand that is implied by disappearance of petroleum products from facilities and activities in the 'primary' supply chain."

The primary supply chain means refineries, blending terminals, gas plants, importers, exporters, bulk terminals and pipelines. It does not include the secondary chain. That is bulk plants and retail stations, and the tertiary chain of end users. So if gasoline moves from a terminal into a station's tank, it counts as "supplied" at that moment, even though no driver has bought it yet.

This leads to three limits:

1. **It is derived, so it inherits every error.** It is built from production, imports, stock changes and exports. An error in any one lands in product supplied. Exports were a big error source before 2016.
2. **Timing differences create noise.** EIA's notes explain that companies reporting inventories are often different from those reporting imports. One company's records may lag another's, so imports and the matching stock build appear in different weeks. EIA says this causes "weekly variations in product supplied."
3. **It is noisy but unbiased over time.** EIA says product supplied is "usually" within plus or minus 2 percent of the monthly PSM figure, and that the gap can average closer to zero over longer periods.

EIA's own advice, given twice in its materials, is to use the four-week moving average. In its words: "We recommend data users analyze the four-week moving average of product supplied to better understand underlying trends in U.S. petroleum consumption."

So product supplied is a reasonable demand proxy over a month. As a single-week signal it is weak, and I would smooth it.

## Implications for this project

First, your series list is sound. No ID needed correcting, and I added three verified extras. Second, the EIA futures series end on 5 April 2024, so the curve comes from Databento instead, with EIA as a cross-check. Third, build the release calendar from EIA's archive links, store the source and retrieval date, and test it with assertions. Treat any release before 3 August 2011 as unverified. Fourth, since the weekly data is almost never revised, the main look-ahead risk is the timestamp, not the value. Save a dated copy of each weekly pull from now on. Fifth, smooth products supplied over four weeks. Treat production changes with care, because rounding changed in November 2024 and because production is a model estimate. Sixth, compute the crude adjustment yourself and keep it as a quality flag. Finally, state in your results that weekly estimates are never final, and that the monthly PSM is EIA's definitive version.

## Sources

- EIA series pages (replace the ID at the end of the link): https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=WCESTUS1&f=W
- EIA futures history page, with the note on 5 April 2024: https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=RCLC1&f=D
- EIA NYMEX futures prices table: https://www.eia.gov/dnav/pet/pet_pri_fut_s1_d.htm
- EIA WTI spot series: https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=RWTC&f=D
- EIA weekly summary table, with production rounding note: https://www.eia.gov/dnav/pet/pet_sum_sndw_dcus_nus_w.htm
- EIA WPSR release schedule: https://www.eia.gov/petroleum/supply/weekly/schedule.php
- EIA WPSR archive: https://www.eia.gov/petroleum/supply/weekly/archive/
- EIA WPSR Appendix B, explanatory notes: https://www.eia.gov/petroleum/supply/weekly/pdf/appendixb.pdf
- EIA FAQ on product supplied across publications: https://www.eia.gov/tools/faqs/faq.php?id=1398&t=6
- EIA Today in Energy, "Crude oil adjustment balances independently developed supply and disposition components" (2 June 2015): https://www.eia.gov/todayinenergy/detail.php?id=21472
- EIA Today in Energy, "EIA's Weekly Petroleum Status Report provides a snapshot of petroleum balances" (10 August 2022): https://www.eia.gov/todayinenergy/detail.php?id=53399
- EIA Today in Energy, "EIA now using near-real-time export data" (31 August 2016): https://www.eia.gov/todayinenergy/detail.php?id=27752
- EIA WPSR revision notice page: https://www.eia.gov/petroleum/supply/weekly/includes/revision-notice.php
- EIA WPSR overview (seen only in a search summary, for the November 2023 adjustment change): https://ir.eia.gov/wpsr/overview.pdf
- RBN Energy on the 2023 adjustment (analyst view, not EIA): https://rbnenergy.com/daily-posts/analyst-insight/unidentified-supplies-rise-all-time-high
