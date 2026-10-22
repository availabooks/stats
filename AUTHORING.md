# Authoring Conventions for This Book

How chapters in *Introduction to Business Statistics in Microsoft Excel* are written and marked up. The plan is in `outline.md`, and the running case is in `reference/case.md`. The platform's general rules are in `tools/system-files/authoring-chapters.md` (in the monorepo), and they apply here too. Many conventions are shared with the JS book (`../js/AUTHORING.md`). Where this file is silent, follow that one.

This file, `outline.md` and `reference/` are not published. The build only reads `chapters/`, `assessments/` and `images/`.

---

## Files and names

- Chapter files are named, not numbered: `chapters/anova.md`, with id `anova`. The order comes from `config.json`, whose `filename` keeps the published URLs (`10.html`). An id must match the end of its file name, and **no id may be the end of another chapter's file name**: the tooling matches by suffix, so ids `1` and `11.md` would collide. Add a chapter to `config.json` only once its file exists.
- Ids: intro, ai-and-r, preparing-data, describing-data, probability, sampling, confidence-intervals, hypothesis-testing, two-groups, anova, categorical, correlation, multiple-regression, capstone.
- **No `#` (H1) headings.** The build adds the chapter title. Use `##` and `###`, unnumbered.
- **Never hard-code a chapter number in text.** Link with `[Title](id){.book-link}`. For a chapter that doesn't exist yet, write its title in plain text (a `.book-link` to a missing id silently breaks).

---

## Chapter structure

1. **Learning Objectives** (`.learning` / `.objectives` box).
2. **An opening business question** from the Ridgeline case, in a paragraph or two.
3. **Sections (`##`) that follow the analysis arc:**
   1. *Prepare the data in Excel.* Specific steps, with the Excel functions or features used.
   2. *How the test works.* Intuition first, then a small worked example that a reader could do with Excel formulas. Say what the test asks, what its assumptions are, and what the result means. This is the heart of the book, so give it the most space.
   3. *Describe the data to AI.* A data description (see below) and an `.ai-conversation` asking for the analysis, often after a short exchange about which test fits.
   4. *Read the script.* Walk through the R script at a high level: what each part does, not R syntax drills.
   5. *Run it in JOLT.* What the reader does, and where the results land.
   6. *Interpret and verify.* Read the output sheet. Cross-check with a built-in Excel function or the Data Analysis ToolPak where one exists. Write the conclusion in business language.
4. **`## Summary`**: a short paragraph or two.
5. **An assessment** draft in `assessments-draft/<chapter-id>.json`, in the JS book's format.

Chapters 1 and 2 are setup chapters and don't follow the arc.

### Callouts

```markdown
::: {.term}
> **Variable** — A characteristic that is recorded for each observation and can differ from one to the next.
:::
```

- `.term` defines a word the first time it appears. Use the same wording for the term everywhere afterward.
- `.note` gives background, `.tip` gives advice, and `.caution` warns about a common mistake that leads to a wrong conclusion.

---

## Formulas and math

- Show Excel formulas in inline code: `=AVERAGE(Survey[spend])`. Prefer structured references once Tables are introduced (chapter 2).
- Use plain notation sparingly. When a formula is needed, give it once in words, once in symbols, and once as an Excel formula.
- Round reported numbers sensibly (2–3 significant digits for statistics; p-values to 3 decimals, or "< 0.001").

---

## AI conversations and R scripts

Same block format as the JS book:

```markdown
::: {.ai-conversation prompt="..." assistant="Claude" status="pending"}
What the reply needs to show.
:::
```

- **Every reply shown is real captured output.** Until it's captured, use `status="pending"` and describe what the reply needs to show. Never write a stand-in reply.
- R code from an AI reply is shown exactly as captured.
- The book does **not** teach R syntax. It teaches readers to read a script well enough to see what data it uses, which test it runs, and where it puts the results, and to spot a script that doesn't match what they asked for.

### The data description

The data description is the main skill the book builds. Chapter 1 introduces it as a standalone block, for chatting with an AI about data. From chapter 2 on, it goes in R for Excel's **2. Ask your AI** box. The app adds a summary of every column itself (names, types, ranges, levels), but it can't know what the columns *mean*. So the reader's part covers:
- what one row is;
- what the important columns mean (units, scale direction, coding);
- the business question;
- what they've learned so far ("I'm in an intro business statistics course and have learned …");
- what they want back (for example "use Welch's t-test and explain how to read the output").

Keep its shape the same in every chapter, so readers learn it by repetition.

### R for Excel (JOLT)

Read `reference/jolt-r.md` before writing about the app. Use its real labels: **1. Data**, **Add a table…**, **2. Ask your AI**, **Copy prompt**, **3. Run R code**, **Run**, **New sheet**, **Copy a prompt to fix it**. Each Excel Table becomes an R data frame with the Table's name (`Survey`, `DailySales`, `Staff`, `CouponTest`, `Stores`). The app is at version 0.1, so keep each of its screens as a `.screenshot-needed` placeholder.

### Example R scripts

A chapter may show a **book-authored** example script. Introduce it as "A script for this usually looks like the one below" and never present it as an AI reply. Rules for these scripts:
- base R only;
- use the data frame names directly, with no file reading;
- call `factor()` on text columns where the analysis needs it;
- end with `excel_out()` calls.

Show them in ```` ```{.code environment="none"} ```` fences. They're checked by running them against the case data, so they must actually run. The text then walks through the script in plain language. It doesn't teach R syntax.

### Getting the data

Readers download the workbook from `images/ridgeline-coffee.xlsx`, built by `reference/make-workbook.py`. Link to it as `[the Ridgeline workbook](images/ridgeline-coffee.xlsx)`. It has one Excel Table per data set, plus a `SurveyRaw` sheet that is deliberately messy and isn't a Table yet (chapter 3 cleans it).

### Excel version

Write for Microsoft 365 Excel on the desktop, which has dynamic arrays, `XLOOKUP` and the Data Analysis ToolPak. Mention it briefly when Excel for the web differs (for example, the full ToolPak isn't available there).

## Screenshots

```markdown
::: {.screenshot-needed file="images/jolt-run-r.png"}
What the screenshot must show.
:::
```

---

## Example data

All data comes from `reference/case-data/`, generated by `reference/generate-case-data.mjs`. Every statistic a chapter quotes must come from `reference/case-facts.md`, which `reference/compute-case-facts.py` builds. If a number you need isn't there, add it to that script. Don't invent rows or numbers. If a chapter needs something new, add it to the generator (with a planted effect if a test should find one) and record it in `reference/case.md`.

---

## Voice

- Plain and direct, in the second person, for college students with no statistics background and some Excel familiarity.
- Short sentences. Define terms before using them.
- Explain *why* a test works before *how* to run it. Avoid "just plug in" language.
- Avoid filler: "superpowers," "dive into," "unlock," "It's not just X — it's Y," and piles of em dashes.
- Be honest about what AI gets wrong without scaring readers off using it. The reader is always the one responsible for the conclusion.
