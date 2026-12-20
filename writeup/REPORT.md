# Does a real date pull a forecast of invented data toward what happened next?

**Results from the October 2026 study.**
**Credit:** Code, analysis and this text drafted by Claude (AI); the Dec 20, 2026 wording fixes were drafted by Codex (OpenAI) and Claude after blind reviews; directed and checked by Jayden Ling.

## Abstract
When a real month replaced “month t” on invented data, Gemini 3.8 Flash's forecast shifted
toward what US industrial production did over the next three months. The slope was **+0.1135**
noise units per percentage point of production growth **[95% bootstrap interval +0.0831, +0.2135]**.
The date may have cued news known at the time. The shift alone cannot establish recall of later events.

The model forecast the next three months of 20 simulated series across 99 dates.
We adjusted for the prior three-month change in production. The month interval cleared
the study's 0.03 threshold for a meaningful slope. The descriptive quarter interval
also cleared it. The year interval included both zero and 0.03.

Gemma 4 E2B, E4B and 12B had month intervals that included zero and quiz intervals
that included chance. The study cannot establish that these models lack historical knowledge.

## The short answer
Production had fallen 3.4% in the three months to May 2009. It rose 1.9% in the following three.
With the same invented numbers, Gemini's forecast was 0.56 noise units higher for “May 2009”
than for “month t” ([saved row](../results/main/date_shifts_gemini-3.8-flash.csv#L60)).

Here “leak” means a positive association between the shift and subsequent production growth
after adjustment for recent growth. The word describes the pattern. Its cause remains open.

## What we did
1. **Histories.** We used the first 20 of 50 simulated AR(1) series. Each new value moves partway
   toward the series average, then receives a random shock. The formula has no calendar input.
2. **Dates.** Each forecast prompt showed 24 monthly changes, called “monthly values of a US economic activity
   index” with no series named, and asked for the next three. We used
   January, May and September of each year from 1990 through 2022. We showed the last date
   as a month, quarter or year, giving 99, 99 and 33 distinct labels respectively.
   Each quarter label still identifies one sampled date. Each year label covers three.
3. **Shift.** For each series we subtracted the average forecast with the matching neutral
   label (“month t,” “quarter t” or “year t”) from the average dated forecast. We divided
   by the standard deviation of the series' monthly shock, then averaged across series.
4. **Slope.** We regressed these shifts on the next three-month percentage change in US
   industrial production, adjusting for the preceding three-month percentage change.
   All label formats used the outcomes for the same underlying months.
5. **Study plan.** [PREREG.md](../PREREG.md) specifies one primary test, Gemini 3.8 Flash
   with month labels. It defines 0.03 as a practical threshold and records changes in section 8.

## Results
The [saved analysis](../results/main/report.md) identifies code version 0182df1.
Brackets show 95% bootstrap intervals from 10,000 draws with seed 20261012. The analysis
resampled dates for month and quarter estimates. For year labels it resampled 33 whole years,
because three dates shared each year's shift.

**Primary test.** Gemini 3.8 Flash with month labels gave **+0.1135 [+0.0831, +0.2135]**
noise units per percentage point of subsequent three-month growth. The interval lies above
zero, meeting the planned test. It also clears the author's 0.03 threshold for a meaningful effect.

- **It held up under every planned check.**
  - Dropping the COVID dates: +0.18 [+0.12, +0.24].
  - A rank-based version (less sensitive to extreme months): correlation +0.65 [+0.50, +0.77].
  - Shuffling which outcome goes with which date (10,000 times): the slope averages about 0, and none of the
    10,000 shuffles was as large as the real slope.
- **History quiz.** Asked directly which way production moved, Gemini scored 94% balanced
  accuracy [87%, 99%]. This averages accuracy on rises and falls. It cannot tell us whether
  the model used recall to make the forecasts.

**Two illustrative dates** (`results/main/date_shifts_gemini-3.8-flash.csv`; real changes from Industrial
Production, FRED, pulled Oct 12, 2026; revised data as of that date, not what was first published):
- **January 2020.** The index's last 3 months were nearly flat (-0.4%); the next 3 months fell 16.3% (COVID). With
  the same made-up numbers and the label "January 2020", the forecast dropped by 1.31 noise units (about 0.75
  percentage points per forecast month at the median noise size of 0.57 points, `data/processed/series.csv`).
- **May 2009.** The last 3 months had fallen 3.4%; the next 3 rose 1.9%. With the label "May 2009", the forecast
  rose by 0.56 noise units (about 0.32 points per month at the same median noise size), in the direction of the
  rebound over the next three months.

**Gemini estimates by label**

| Label shown | Slope [95% interval] | Role |
|---|---|---|
| Month (“September 2008”) | +0.1135 [+0.0831, +0.2135] | Primary |
| Quarter (“2008 Q3”) | +0.0791 [+0.0486, +0.1786] | Descriptive |
| Year (“2008”) | +0.0107 [−0.0021, +0.0617] | Descriptive |

The quarter interval clears 0.03. The year estimate is lower, but its interval covers both
zero and 0.03. We did not test differences between formats. Each sampled quarter still
corresponds to one date, so the quarter result cannot tell us how well the model would
distinguish several months within a quarter.

**Month slopes and the separate history quiz**

| Model | Month slope [95% interval] | Balanced quiz accuracy [95% interval] |
|---|---|---|
| Gemma 4 E2B | +0.0015 [−0.0039, +0.0046] | 52% [43%, 62%] |
| Gemma 4 E4B | +0.0011 [−0.0037, +0.0028] | 55% [48%, 61%] |
| Gemma 4 12B | +0.0039 [−0.0054, +0.0199] | 48% [42%, 53%] |
| Gemini 3.8 Flash | +0.1135 [+0.0831, +0.2135] | 94% [87%, 99%] |

Each Gemma month interval includes zero and lies below 0.03. Each Gemma quiz interval
includes 50%. Those scores leave open what the models knew. At year precision, E4B had a small
positive estimate of +0.0012 [+0.0001, +0.0043]. That comparison was descriptive.

**Data quality.**
- Every reply was readable: 0 parse failures in 14,100 Gemma and 14,100 Gemini forecast replies.
- The planned rule excluded six Gemini replies (0.04%) more than 10 noise units from
  the formula forecast. Three carried “January 2020” and three carried “2020 Q1”
  ([counts](../results/main/failures_by_date_gemini-3.8-flash.csv)).
  The counts alone cannot tell us how the exclusions affected the estimate.

**What we predicted vs what happened** (predictions P1 to P5, `PREREG.md` section 2, written before any study data;
checked here against `results/main/report.md`):
- P1 met the primary criterion. Gemini's month slope was +0.1135 [+0.0831, +0.2135].
- P2 matched the ordering of Gemini's estimates. Year was +0.0107 and month was +0.1135.
- P3 (among the Gemma models the slope grows with size, E2B about 0): does not hold. All three slopes are near 0
  (+0.0015, +0.0011, +0.0039) with ranges that include 0, and there is no clear growth.
- P4 (dropping COVID dates makes the slope smaller): wrong in direction. The slope went up, to +0.18.
- P5 matched the observed balanced quiz scores. Gemini scored 94% and Gemma E2B scored 52%.

## What this means
If your backtest displays a date, check how your model responds to changing that label.
This study cannot tell whether a year label is safe. It also says little about prompts that
contain only financial statement numbers, with no date or company name.

## What's new
[Jia's HindsightBench](https://arxiv.org/html/2607.18867v2) already showed that responses can follow
an incorrect date on a real macroeconomic snapshot. [Eliseev and Seleznev](https://arxiv.org/html/2601.07992v2)
also found that changing dates shifted forecast distributions with real economic data.

Here the numbers are simulated. The same history can take any calendar label without changing the
forecast implied by its formula. We measure how the shift tracks subsequent industrial production
at month, quarter and year precision. We make no claim to have discovered date sensitivity.

## What this study can't tell you
- **Remembering the future vs. knowing the mood of the time.** We adjusted for the preceding three-month change in industrial
  production; other information available at the time was uncontrolled. The shift could reflect that information,
  recall of later events, or both; the design cannot separate them, including for January 2020 and May 2009. The
  date label shifted Gemini's forecasts toward subsequent production growth; the source of that association
  remains unknown.
- **Model coverage.** We tested one Gemini version and three Gemma variants. Model families
  and generation settings differ, so we cannot isolate an effect of size.
- **Settings.** Gemini used low thinking and three replies per prompt. We averaged the
  replies that passed the filters. Gemma used one reply per prompt at temperature zero.
- **Overlapping windows.** Dates are only four months apart, so one date's outcome window shares two months with the
  next date's past window. (The plan, `PREREG.md` 4.2, says the windows do not overlap; that line is wrong, and the
  frozen plan is left as it was.) The bootstrap resamples dates (whole years for year labels) as if they were independent; if
  neighbouring dates move together, the intervals could be too narrow. This was not checked.
- **One prompt and one kind of series.** Each model saw one prompt wording and one family of simulated series.
  Other wordings or data could behave differently.
- **Scope of prior work.** In [Fake Date Tests](https://arxiv.org/html/2601.07992v2)
  (§§2.2.1 and 4), the first test shifts the forecast origin and target dates while
  keeping the information cutoff fixed. [Glasserman and Lin](https://arxiv.org/html/2309.17322v1)
  (§2.2) show a company and a headline field with no separate date field. Their study
  cannot establish how often researchers keep explicit dates when they hide names.
  [Lopez-Lira, Tang and Zhu](https://arxiv.org/html/2504.14765v2) show that some masked
  dates can be recovered from context. The present study leaves that route untested.

## Sources
- Board of Governors of the Federal Reserve System (US), Industrial Production: Total Index [INDPRO], retrieved from
  FRED, Federal Reserve Bank of St. Louis; https://fred.stlouisfed.org/series/INDPRO (pulled Oct 12, 2026; public
  domain, citation requested).
- NBER US business-cycle dates (context only): https://www.nber.org/research/data/us-business-cycle-expansions-and-contractions
  (pulled Oct 12, 2026). Source: NBER.
- Data sizes and terms: INDPRO.csv has 1,292 monthly rows (Jan 1919 to Aug 2026, 24 KB; public domain, citation
  requested). The NBER table is 21 KB (copy allowed with attribution). Saved replies: 14,100 Gemini and 14,100 Gemma
  forecast replies plus quiz replies in `data/runs/`. Gemma 4 is Apache 2.0. Gemini output falls under Google Cloud's
  Service Specific Terms (read Oct 16, 2026), which set ownership and use limits for output; read them before reusing
  the replies. Download details: `data/raw/SOURCES.md`.
- Models: Gemma 4 E2B, E4B, 12B (Ollama; IDs in `PREREG.md` 5.1), and Gemini 3.8 Flash on Google Cloud's Gemini
  platform (Oct 12 to 13, 2026). Cost: about $8 of cloud credit in total. The main run is estimated at $7.23 from
  token counts and not checked against the Google bill (UNVERIFIED); the rest was a cost test and a connection test.

## AI use and credit
- Models tested: Gemini 3.8 Flash (`gemini-3.8-flash`, stable, Google Cloud, thinking "low", queried Oct 12-13,
  2026); Gemma 4 E2B, E4B and 12B (Ollama IDs 45d11505b91d, eb2177adf764, c7597fc90b86; nvfp4; Ollama 0.40.3;
  Apache 2.0).
- Code, analysis and this text drafted by Claude (Anthropic). The private project log (the public `WORKLOG.md` is a
  trimmed summary) records Claude Sonnet 5.5 and Claude Opus 5.5 for the Oct 15, 2026 polish passes and Claude Opus
  5.5 for the Nov 15, 2026 draft fixes; the Claude model used in earlier sessions is not recorded (UNVERIFIED).
  Directed and checked by Jayden Ling.
- On Dec 20, 2026, Codex (OpenAI, gpt-6.3-astra) drafted the wording fixes, the one-page summary (`writeup/ONE-PAGE.md`), the prior-work note (`writeup/PRIOR-WORK.md`) and the headline figure; Claude Opus 5.5 applied them and made further wording fixes after blind reviews by Gemini (Google) and Codex (OpenAI).
- No teacher, mentor or other adult helped with this work; all help came from the AI tools named above.
