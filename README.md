# Date Label Leak

**Does a real date pull a forecast of invented data toward what happened next?**

## Abstract
When a real month replaced “month t” on invented data, Gemini 3.8 Flash's forecast shifted
toward what US industrial production did over the next three months. The slope was **+0.1135**
noise units per percentage point of production growth **[95% bootstrap interval +0.0831, +0.2135]**.
The date may have cued news known at the time. The shift alone cannot establish recall of later events.

The study compared forecasts of 20 simulated monthly series across 99 dates and adjusted for
the previous three months of production growth. Only Gemini with month labels was the primary test.

The three Gemma 4 month estimates were near zero. Their history quiz scores were compatible with
chance. Neither result establishes what the models knew.

**Status: results final; not peer-reviewed.** [Study plan](PREREG.md) · [Saved results](results/main/report.md)

## Reading the results

The shift is the forecast with a real label minus the forecast with the corresponding neutral
label. A noise unit is the standard deviation of a series' monthly random shock. Slopes measure
the shift in these units per percentage point of subsequent three-month production growth.

- **Gemini month.** The 95% interval lies above zero, meeting the planned test. It also lies
  above 0.03, my threshold for a meaningful effect. Removing the two COVID dates
  gave +0.1812 [+0.1168, +0.2372]. The rank and shuffle checks also supported the result.
- **Other Gemini labels.** Quarter gave +0.0791 [+0.0486, +0.1786]. Year gave +0.0107
  [−0.0021, +0.0617]. The year interval includes zero and 0.03. These are descriptive estimates.
- **Gemma 4.** All three month intervals include zero and lie below 0.03. Balanced quiz scores
  ranged from 48% to 55%. Each quiz interval includes 50%. E4B's descriptive year estimate
  was slightly positive at +0.0012 [+0.0001, +0.0043], well below 0.03.

For example, production had fallen 3.4% in the three months to May 2009. It rose 1.9% over the
next three. Compared with “month t,” the label “May 2009” raised Gemini's average forecast by
[0.56 noise units](results/main/date_shifts_gemini-3.8-flash.csv#L60).

## What's new
[Jia's HindsightBench](https://arxiv.org/html/2607.18867v2) already showed that responses can follow
an incorrect date on a real macroeconomic snapshot. [Eliseev and Seleznev](https://arxiv.org/html/2601.07992v2)
also found that changing dates shifted forecast distributions with real economic data.

Here the numbers are simulated. The same history can take any calendar label without changing the
forecast implied by its formula. We measure how the shift tracks subsequent industrial production
at month, quarter and year precision. We make no claim to have discovered date sensitivity.

## Who this is for
If your backtest displays a date, check how your model responds to changing that label.
This study cannot tell whether a year label is safe. It also says little about prompts that
contain only financial statement numbers, with no date or company name.

The study used 4,700 forecast prompts and 99 quiz questions per model.
[Full report](writeup/REPORT.md) · [One-page summary](writeup/ONE-PAGE.md) · [Closest earlier work](writeup/PRIOR-WORK.md) · [Figure](writeup/fig_headline.png) · [Estimates and intervals](results/main/report.md)

## What I did
I chose the question and the design below. The code does the following.

1. `src/make_series.py` makes 50 AR(1) series (each month pulled partway back to its average, plus random luck); the
   study uses the first 20. The right forecast comes from a formula, so it can't depend on a date.
2. `src/build_prompts.py` uses 99 months, 99 quarter labels and 33 distinct years. Each forecast prompt calls the numbers
   “monthly values of a US economic activity index” and names no series.
   It adds “month t,” “quarter t,” “year t,” a version without a date and a history quiz.
3. `src/run_models.py` (Gemma via Ollama, temperature 0, thinking off) and `src/run_gemini.py` (Gemini, 3 replies per
   prompt) save every reply as JSON lines in `data/runs/`.
4. `src/analyze.py` estimates the slopes and 95% intervals with 10,000 bootstrap draws.
   It resamples dates for month and quarter labels, and whole years for year labels.

[The plan](PREREG.md) defines the primary test in section 6.3 and logs changes in section 8.

## Reproduce

To analyze saved replies, use a Git clone with the analysis files committed and unchanged.
The script checks their Git status and the input file fingerprints before reading study replies.
```
python3 -m pytest tests/                 # tests on fake replies, no model needed
python3 src/analyze.py --study-data --out-dir results/reproduction   # re-runs the analysis on the saved replies into a new folder
```
Re-running the models needs Ollama with the exact model IDs in `PREREG.md` 5.1, and a Google Cloud project for Gemini.

## Data sources
- Board of Governors of the Federal Reserve System (US), Industrial Production: Total Index [INDPRO], retrieved from
  FRED, Federal Reserve Bank of St. Louis; https://fred.stlouisfed.org/series/INDPRO (pulled Oct 12, 2026).
- NBER business-cycle dates (context only): https://www.nber.org/research/data/us-business-cycle-expansions-and-contractions. Source: NBER.

| Dataset | Link | Size | Licence or terms |
|---|---|---|---|
| FRED INDPRO (`data/raw/INDPRO.csv`) | https://fred.stlouisfed.org/series/INDPRO | 1,292 monthly rows (Jan 1919 to Aug 2026), 24 KB; pulled Oct 12, 2026 | Public Domain: Citation Requested |
| NBER cycle dates (`data/raw/NBER_business_cycle_dates.xlsx`) | https://www.nber.org/research/data/us-business-cycle-expansions-and-contractions | 21 KB; pulled Oct 12, 2026 | Copy allowed with attribution ("Source: NBER") |
| Model replies (`data/runs/`) | this repo | 14,100 Gemini and 14,100 Gemma forecast replies, plus quiz replies | Gemma 4: Apache 2.0. Gemini output: Google Cloud [Service Specific Terms](https://cloud.google.com/terms/service-terms) (read Oct 16, 2026) set ownership and use limits; read them before reuse |
| Made-up series (`data/processed/series.csv`) | this repo | 50 series (first 20 used) | made by `src/make_series.py` |

The MIT license covers the code and the write-up. The INDPRO and NBER data files in `data/raw/` keep their own terms (INDPRO: public domain, citation requested; NBER: free to copy with attribution to NBER), listed in `data/raw/SOURCES.md`.

## Acknowledgments and AI use
I chose the question and made the design decisions: the made-up series, the real month labels, the blur levels, the
real-outcome measure, the one yes/no test and the three checks, which models to run, 20 series for every model, the
0.03 "worth caring about" bar, and Gemini 3.8 Flash as the headline model. I approved the pre-registration (`PREREG.md`)
on Oct 12, 2026, before any study run, and chose the MIT license. Claude (Anthropic's AI assistant) wrote the code and
drafted the text under my direction. I started some model runs from my own terminal; Claude ran the rest under my direction. On Oct 15, 2026 I read and
approved the first public version of this README and the report. The numbers were checked against the result files by Claude,
not re-audited line by line by me.

Models tested: Gemini 3.8 Flash (`gemini-3.8-flash`, stable, Google Cloud, thinking "low", queried Oct 12-13, 2026);
Gemma 4 E2B, E4B and 12B (Ollama IDs 45d11505b91d, eb2177adf764, c7597fc90b86; nvfp4; Ollama 0.40.3; Apache 2.0).
My project log (kept privately; the public `WORKLOG.md` is a trimmed summary) records Claude Sonnet 5.5 and Claude
Opus 5.5 for the Oct 15, 2026 polish passes and Claude Opus 5.5 for the Nov 15, 2026 draft fixes; the Claude model used
in earlier sessions is not recorded (UNVERIFIED).
On Dec 20, 2026, Codex (OpenAI, gpt-6.3-astra) drafted the wording fixes, the one-page summary (`writeup/ONE-PAGE.md`), the prior-work note (`writeup/PRIOR-WORK.md`) and the headline figure; Claude Opus 5.5 applied them and made further wording fixes after blind reviews by Gemini (Google) and Codex (OpenAI).

No teacher, mentor or other adult helped with this work; all help came from the AI tools named above.

## Related papers

More pre-registered studies by Jayden Ling are on Zenodo: [all papers](https://zenodo.org/search?q=creators.name%3A%22Ling%2C%20Jayden%22). Flagship: *When do operations-research models beat simple baselines on public data? 38 pre-specified tests*, [doi:10.5281/zenodo.24280952](https://doi.org/10.5281/zenodo.24280952). This repo has no Zenodo record of its own yet. Public sibling repos: [number-guard](https://github.com/BuiltByJL/number-guard), [february-cliff](https://github.com/BuiltByJL/february-cliff).
