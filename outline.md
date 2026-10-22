# Outline: Introduction to Business Statistics in Microsoft Excel

Working plan for the book. It isn't published. All 14 chapters are drafted in `chapters/` (file names are listed in AUTHORING.md), with assessment drafts in `assessments-draft/`. Conventions are in `AUTHORING.md`, and the running case is in `reference/case.md`.

---

## What the book is

An introductory business statistics text for a 14-week college semester, for students with no statistics background.

Three ideas hold it together:

1. **Students understand each test before they run it.** Every chapter explains, in plain language and with a small worked example, what a test asks, how it works, what its assumptions are, and how to read its result. Understanding is the goal; the arithmetic is not.
2. **AI is part of the method from week 1.** Students learn to describe their data and their question to an AI assistant, to talk with it about which analysis fits, and to have it write an R script. They don't need to learn R. They do need to learn to read what the script does and check its results.
3. **Excel is home base.** Data starts in Excel and is prepared there, and results come back there to be read, checked and presented. Students get real Excel practice every week: Tables, formulas, PivotTables, charts and built-in statistical functions.

### The workflow (every analysis chapter)

```
 Excel: prepare the data  →  AI: describe data + question  →  AI writes an R script
        ↑                                                            ↓
 Excel: read, check, present  ←  results written to a sheet  ←  JOLT runs the R script
```

- **R for Excel**, an app in **JOLT** (https://jolt.availabooks.com/), runs R inside Excel. It turns Excel Tables into R data frames, builds the prompt for the reader's AI, runs the code the AI returns, and writes results to sheets with `excel_out()`. Its regression output follows the Analysis ToolPak's layout. See `reference/jolt-r.md`.
- **Verify** with Excel whenever Excel has a matching function (`T.TEST`, `CORREL`, `LINEST`, `CHISQ.TEST`, the Data Analysis ToolPak). "Two tools, one answer" is a habit the book builds.

### The data description

The data description is the main skill students practise with AI. Chapter 1 introduces it as a standalone block. From chapter 2 on, it goes in R for Excel's "Ask your AI" box, which adds the column summaries itself:

```
Each row of <data frame> is <one unit>. <What the key columns mean: units, scale direction, coding.>
Question: <the business question in plain words>.
I'm in an intro business statistics course and have learned <methods so far>.
Please <the analysis, if decided>, send the key results to Excel with excel_out(), and explain how to read them.
```

---

## Chapter plan (one per week)

| Wk | Chapter (id) | Statistical ideas and tests | Excel skills | Case question |
|---|---|---|---|---|
| 1 | Statistics, Data, and AI in Business (`intro`) | why statistics; data, observations, variables; types of variables; populations, samples, parameters, statistics; descriptive vs. inferential | reading a table; Excel's grid vocabulary | Meet Ridgeline; which questions can data answer? |
| 2 | Working with AI and R for Excel | the data description; prompting for an analysis; reading an R script at a high level; the full round trip; checking AI output | Excel Tables, structured references, named ranges | First round trip: count survey responses by store |
| 3 | Preparing Data in Excel | tidy data; types and coding; missing values; duplicates; outliers | sort/filter, `TRIM`, `PROPER`, `IF`, `XLOOKUP`, Remove Duplicates, a first look at Power Query | Clean `survey_raw.csv` |
| 4 | Describing Data | center (mean, median, mode), spread (range, IQR, SD), shape, percentiles, z-scores | `AVERAGE`, `MEDIAN`, `STDEV.S`, `PERCENTILE.INC`, `QUARTILE.INC`, PivotTables, histograms, box plots | What does a typical day look like at each store? |
| 5 | Probability and Distributions | probability rules; discrete vs. continuous; binomial; normal; the empirical rule | `BINOM.DIST`, `NORM.DIST`, `NORM.S.DIST`, `NORM.INV` | How likely is a 600-transaction day? |
| 6 | Sampling and the Central Limit Theorem | sampling distributions; standard error; why sample means are close to normal | `RAND`, `RANDARRAY`, simulation in a sheet, Data Tables | Simulating surveys of different sizes |
| 7 | Confidence Intervals | intervals for a mean (t) and a proportion; margin of error; sample size | `T.INV.2T`, `CONFIDENCE.T`, `CONFIDENCE.NORM` | Average spend; share who would recommend |
| 8 | Hypothesis Testing | null and alternative; test statistic; p-value; significance level; Type I/II errors; one-sample t; practical vs. statistical significance | `T.DIST`, `T.DIST.2T`, `T.DIST.RT` | Is the average wait more than 4 minutes? |
| 9 | Comparing Two Groups | independent two-sample t (Welch); paired t; two-proportion z | `T.TEST`, ToolPak t-tests | Promo days; the coupon test; trained vs. untrained staff |
| 10 | Comparing Many Groups | one-way ANOVA; F statistic; Tukey post-hoc; assumptions | ToolPak ANOVA as a cross-check | Satisfaction by region |
| 11 | Relationships in Categorical Data | contingency tables; chi-square test of independence; goodness of fit | PivotTable counts, expected counts by formula, `CHISQ.TEST` | Order type vs. would recommend |
| 12 | Correlation and Simple Regression | scatterplots; correlation r; least squares; slope and intercept; R²; testing the slope; prediction vs. causation | `CORREL`, `SLOPE`, `INTERCEPT`, `RSQ`, chart trendlines | Wait time → satisfaction |
| 13 | Multiple Regression | several predictors; dummy variables; adjusted R²; reading coefficients; residual checks; multicollinearity | `LINEST`, dummy columns with `IF` | What drives daily transactions? |
| 14 | Communicating Results: Capstone | choosing the right test (a decision guide); writing a findings memo; honest charts; an end-to-end analysis | report sheet, chart formatting | A recommendation memo for the owners |

Possible later additions, outside the 14 weeks: time series and forecasting (`FORECAST.ETS`), nonparametric tests, a quality-control chart.

---

## Each analysis chapter

See `AUTHORING.md` for the full arc. In short: the business question, then preparing the data in Excel, how the test works (intuition first, then a worked example small enough to do by formula), the data description and AI conversation, the R script (read before running), the JOLT run, the results sheet, interpretation and verification in Excel, a summary, and the assessment.

## Open items

- R for Excel is at v0.1 and hasn't been tested in real Excel task panes yet (see `reference/jolt-r.md`). Re-check its labels before release, and take the screenshots.
- Confirm the build publishes `images/ridgeline-coffee.xlsx` (it's not an image). If it doesn't, find another home for the download.
- Capture real AI replies (all `status="pending"` for now). Copy the JS book's `tools/capture.mjs` when ready.
- Decide whether the book needs a learner profile (`skills.yaml`) like the JS book. It may be less needed here: the "What I know" line in the data description does a similar job.
