# Can a calendar label shift a forecast of made-up data?

**With month labels, yes for Gemini 3.8 Flash.** On average, changing the month on the same numbers pulled its forecast toward what US industrial production actually did next. [Results, report.md:4-10](../results/main/report.md#L4-L10)

Consider **May 2009**. Production fell **3.4%** over the preceding three months, then rose **1.9%** over the next three. Replacing “month t” with that date raised Gemini's forecast by **0.56 noise units**. [date_shifts_gemini-3.8-flash.csv:60](../results/main/date_shifts_gemini-3.8-flash.csv#L60)

## Design

- Models forecast the next **3 months** of **20 simulated series** across **99 dates**. The simulation ignores the calendar. Each forecast prompt called the numbers a US economic activity index. [REPORT.md](REPORT.md)
- The study compared dated forecasts with neutral ones, adjusting for the preceding **3 months** of production growth. [PREREG.md:268-282](../PREREG.md#L268-L282)

## How far did Gemini lean?

A noise unit is a typical random monthly shock. The slope measures the shift in those units per percentage point of subsequent production growth. Brackets show **95% bootstrap intervals**. [report.md:3-4](../results/main/report.md#L3-L4)

| Label | Slope [interval] | Saved result |
|---|---:|---|
| **Month** | **+0.1135 [+0.0831, +0.2135]** | [report.md:70](../results/main/report.md#L70) |
| Quarter | +0.0791 [+0.0486, +0.1786] | [report.md:71](../results/main/report.md#L71) |
| Year | +0.0107 [−0.0021, +0.0617] | [report.md:72](../results/main/report.md#L72) |

Month was the only primary test. Its interval clears the study's **0.03** threshold for a meaningful effect. Quarter and year are descriptive. The year interval still allows an effect that large. [PREREG.md:284-297](../PREREG.md#L284-L297) · [PREREG.md:326-333](../PREREG.md#L326-L333)

## What remains open

Dates can cue news already known at the time. The study cannot separate that knowledge from recall of later events. The Gemma month intervals include zero, and the Gemma quiz scores are compatible with chance. [REPORT.md](REPORT.md)

Check visible dates in historical backtests. These findings say little about prompts containing financial statement numbers alone or about trading returns.

[Figure](fig_headline.png) · [Full report](REPORT.md) · [Saved estimates](../results/main/report.md) · [Repository: github.com/BuiltByJL/date-label-leak](https://github.com/BuiltByJL/date-label-leak)

*Drafted by Codex (OpenAI, gpt-6.3-astra) on Dec 19-20, 2026 from the saved results; applied by Claude Opus 5.5, which added the sentence on the prompt wording.*
