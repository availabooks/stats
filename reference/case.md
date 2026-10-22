# Ridgeline Coffee Co.: The Running Case

Ridgeline Coffee Co. is a fictional regional coffee chain with 12 stores in three regions. Every chapter uses its data. Readers act as a new analyst in the head office who answers questions for the owners and managers.

The data comes from `generate-case-data.mjs` (fixed seed). Run `node reference/generate-case-data.mjs` from the book folder to recreate `reference/case-data/`. **Don't invent numbers in a chapter.** If a chapter needs more data, add it to the generator and regenerate.

## The people

- **Dana Whitfield**, co-owner. Focused on growth; asks "Is it worth it?"
- **Marcus Bell**, co-owner. Focused on operations and customers.
- **Rosa**, Metro regional manager, worried about wait times.
- The reader: a new analyst, part-time while finishing a business degree.

(These are invented characters. Use the names consistently.)

## The tables

| File | Rows | One row is… | Columns |
|---|---|---|---|
| `stores.csv` | 12 | a store | store_id, store_name, region (Metro / Suburban / Mountain), opened_year, seats, drive_thru |
| `daily_sales.csv` | 4,380 | one store on one day of 2025 | date, day_of_week, store_id, promo_day, high_temp_f, transactions, avg_ticket, revenue |
| `survey.csv` | 600 | a customer survey response | response_id, visit_date, store_id, age, loyalty_member, visits_per_week, order_type, wait_minutes, satisfaction (1–10), spend, would_recommend |
| `survey_raw.csv` | 603 | the same survey before cleaning | blanks, inconsistent Yes/No text, "$" amounts, lowercase order types, 3 duplicate rows |
| `staff.csv` | 104 | an employee | employee_id, name, store_id, role, tenure_months, completed_training, hours_per_week, hourly_wage, customer_rating (1–5) |
| `coupon_test.csv` | 1,000 | a loyalty customer in a randomized test | customer_id, group (Control / Coupon), redeemed, visits_next_30, spend_next_30 |

## Planted effects (the answers later chapters should find)

| Question | Chapter (outline week) | What's planted |
|---|---|---|
| Do promo days bring in more customers? | 9 (two groups) | ~10% more transactions; average ticket ~$0.30 lower |
| Did the mobile coupon work? | 9 (two groups, proportions) | Coupon group spends ~$3–4 more and visits more over 30 days; 34% redeem |
| Does satisfaction differ by region? | 10 (ANOVA) | Mountain > Suburban > Metro |
| Are order type and recommending related? | 11 (chi-square) | Indirect, through wait time (mobile waits less) |
| Does training improve customer ratings? | 9 / 13 | Trained staff rate ~0.3 higher |
| How does waiting affect satisfaction? | 12 (simple regression) | About −0.3 points per minute of waiting |
| What drives daily transactions? | 13 (multiple regression) | Promo, weekend, drive-thru, seats, season, heat above 65°F |
| Are loyalty members more frequent visitors? | 9 | Members ~4.4 visits/week vs. ~1.7 |

The survey's `satisfaction` is a 1–10 rating. Chapter 1 uses it as the example of an ordinal variable that is often analyzed as if it were numeric.

## Business targets used in the chapters

Chapters 7–8 introduce these. Use them the same way everywhere.

- **4 minutes**: Ridgeline's service goal for average wait (Rosa believes it's being missed). Tested in chapter 8.
- **$8.25**: Dana's budget assumption for average spend per visit.
- **7.5**: the owners' goal for average satisfaction (1–10 scale).
