# R for Excel (the JOLT app the book uses)

Notes for authors, taken from the app's source in `F:\code\jolt-apps\r` (`main.js`, `prompt.js`, `jolt.R`, `HANDOFF.md`) on 2026-10-22. The app is **version 0.1** and hasn't yet been tested in a real Excel task pane, so labels may change. Re-check the source before a chapter goes final, and keep JOLT screens as `.screenshot-needed` placeholders until then.

## What it is

**R for Excel** is an app that runs inside **JOLT**, an add-in for Excel (https://jolt.availabooks.com/). It runs real R (webR, which is R compiled to WebAssembly) inside Excel's task pane, so **readers install nothing but the add-in**. The first start downloads about 30 MB ("Starting R… The first time, this downloads about 30 MB."), and later starts use the browser cache. The status line then reads "R 4.x is ready."

Tagline in the app: "Run R on your workbook's data. Your AI assistant writes the code, and the results go back into Excel."

## The task pane, top to bottom

1. **1. Data**: "Choose the data R should see. Each becomes a data frame in R, read again from the workbook each time you run."
   - **Add selected data** (a selected range; there's a "headers" checkbox) or **Add a table…** (a drop-down of the workbook's Excel Tables).
   - Each source becomes an R **data frame**. A Table's data frame is named after the Table: `Survey`, `DailySales`, `Staff`, `CouponTest`, `Stores`. The name can be edited ("The name of this data frame in R").
   - Each source lists its columns and their detected types: `number`, `text`, `date`, `datetime`, `logical`.
   - In R, text columns are **character, not factor**. Blank or error cells are **NA**. Dates are Date values.
2. **2. Ask your AI**: "Describe what you want to find out. The prompt tells your AI assistant about the data and how this R works."
   - A question box. Its placeholder reads: "For example: Does advertising spend predict sales? Is the difference between regions significant?"
   - **Copy prompt** (the main button). There's an **Include 5 sample rows** checkbox, and **Show the prompt** previews it.
   - The prompt the app builds already contains: "## What I want to find out" (the reader's question), "## The data" (a table of each data frame's columns, R type and a summary: min/mean/max for numbers, the levels and counts for text with ≤12 values, NA counts, and optionally 5 sample rows), and "## The R environment" (no files or internet, `excel_out()`, what to send back).
   - **Teaching point:** the app describes the *columns* automatically. It can't know what they *mean* (units, scale direction, what a row is, the business context) or which methods the reader has learned. So the book's **data description** goes in the question box: meaning, context, the business question, and "I'm in an intro course and know …".
3. **3. Run R code**: a code box ("Paste the R code from your AI here, then click Run (or press Ctrl+Enter)."). **Pasting a whole AI reply keeps just the code** (it extracts the fenced block). Also **Run**, **Examples…**, and **Restart R** ("Start a fresh R session, clearing every variable").
4. **Results**:
   - The R console output (printed results).
   - Plots, each with **Insert into Excel**.
   - An **output card** for each `excel_out()` call, with a preview and buttons **New sheet** and **At selected cell**.
   - **Send everything to a new sheet**, and **Console to sheet**.
   - On an error: "Error: …" and **Copy a prompt to fix it**. The fix prompt holds the code, the error and the data description, ready to paste back to the AI.

## excel_out()

Already defined in R. The AI is told to use it.

```r
excel_out(x, "Title")                                   # an output card; the reader chooses where it goes
excel_out(x, "Title", sheet = "Results", cell = "A1")   # written straight to that sheet after the run
excel_out(df, "Title", table = TRUE)                    # a data frame as an Excel Table
```

How each kind of result is laid out in the sheet:
- **Test results** (`t.test`, `chisq.test`, `cor.test`, `prop.test`, …): a two-column block headed by the method name (for example "Welch Two Sample t-test"). Its rows are Data, the estimates (for example "mean of x"), "Hypothesized …", the statistic ("t", "X-squared"), the parameter ("df"), "P-value", "Alternative", and "Lower 95%" / "Upper 95%".
- **`lm`**: laid out **like Excel's Analysis ToolPak regression output**. That's "SUMMARY OUTPUT", "Regression Statistics" (Multiple R, R Square, Adjusted R Square, Standard Error, Observations), an ANOVA table (df, SS, MS, F, Significance F), then a coefficients table (Coefficients, Standard Error, t Stat, P-value, Lower 95%, Upper 95%). Readers can compare it cell for cell with the ToolPak.
- **`aov`**: the ANOVA table. **`TukeyHSD`**: one table per factor, titled "Tukey HSD: <factor>".
- Data frames, matrices, `table()` results and named vectors become grids. Anything else is written as printed text.

## How chapters should show this

- **Steps:** add the Table in **1. Data**, write the question in **2. Ask your AI**, click **Copy prompt**, paste it into the AI, then paste the AI's reply into **3. Run R code** and click **Run**. Send the output card to a **New sheet**.
- Book-authored example scripts must:
  - use the Table's data frame name (`Survey`, …) directly and never read files;
  - call `factor()` on a text column where needed;
  - handle NA (`na.rm = TRUE`);
  - end with `excel_out()` calls.
- **Use base R only** (`t.test`, `aov`, `TukeyHSD`, `chisq.test`, `prop.test`, `cor`, `cor.test`, `lm`, `summary`, `table`, `aggregate`, `tapply`, `quantile`, `sd`, `mean`). Every package is a download.
