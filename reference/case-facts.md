# Case facts (generated, do not edit)

Computed by `compute-case-facts.py` from `case-data/`. Quartiles use the same method as Excel's `QUARTILE.INC` / `PERCENTILE.INC`. SDs are sample SDs (`STDEV.S`). Quote these numbers; round in the chapter as AUTHORING.md says.

## Overview counts (chapters 1–2)

- Survey responses by store: S01 54, S02 60, S03 51, S04 52, S05 49, S06 48, S07 34, S08 62, S09 47, S10 53, S11 37, S12 53
- Survey responses by region: Metro 217, Mountain 190, Suburban 193
- Survey by order type: Counter 345, Mobile 136, Drive-thru 119
- Would recommend: 407 of 600; loyalty members 247
- Daily sales rows 4380; total revenue $11,196,559.57; total transactions 1,555,717
- Revenue by store (2025 total): Downtown $1,121,725, University $1,189,884, Riverside $1,242,010, Old Town $1,041,590, Maple Grove $982,085, Lakeside $1,005,793, Westfield $951,129, Cedar Park $809,735, Pine Ridge $687,901, Summit $750,564, Aspen Falls $666,311, Timberline $747,833
- Staff by role: Barista 68, Shift Lead 24, Manager 12; completed training 63 of 104
- Coupon test: Coupon 517, Control 483; redeemed 166 of 517 coupon customers

## Data preparation: survey_raw.csv (chapter 3)

- Rows 603 (survey.csv has 600); exact duplicate rows: 3 (duplicated response_ids: R0058, R0212, R0487)
- Blank age: 21 rows; blank wait_minutes: 17 rows
- loyalty_member distinct values: 'No' 334, 'Yes' 232, 'No ' 10, 'yes' 6, 'no' 6, ' Yes' 6, 'Y' 3, 'N' 3, 'YES' 3
- spend stored as text with '$': 38 rows
- order_type distinct values: 'Counter' 334, 'Mobile' 130, 'Drive-thru' 119, 'counter' 13, 'mobile' 6, 'drive-thru' 1
- Effect of dropping blanks: mean age with blanks excluded (raw, deduped) 36.908 vs clean 36.830

## Describing data (chapter 4)

- **Daily transactions, all stores** (n = 4380): mean 355.187, median 345.000, SD (STDEV.S) 88.766, min 187.000, Q1 282.000, Q3 417.000, max 678.000, IQR 135.000, skewness (SKEW) 0.490
- **Daily revenue, all stores ($)** (n = 4380): mean 2556.292, median 2489.640, SD (STDEV.S) 640.978, min 1312.240, Q1 2032.178, Q3 2996.205, max 4841.550, IQR 964.027, skewness (SKEW) 0.498
- **Survey spend ($)** (n = 600): mean 8.475, median 8.615, SD (STDEV.S) 2.584, min 2.250, Q1 6.810, Q3 10.192, max 16.540, IQR 3.382, skewness (SKEW) -0.030
- **Survey wait_minutes** (n = 600): mean 4.448, median 4.400, SD (STDEV.S) 2.347, min 0.500, Q1 2.800, Q3 6.100, max 12.000, IQR 3.300, skewness (SKEW) 0.298
- **Survey age** (n = 600): mean 36.830, median 37.000, SD (STDEV.S) 12.510, min 18.000, Q1 27.000, Q3 46.000, max 73.000, IQR 19.000, skewness (SKEW) 0.246
- **Survey visits_per_week** (n = 600): mean 2.830, median 2.000, SD (STDEV.S) 2.103, min 0.000, Q1 1.000, Q3 4.000, max 14.000, IQR 3.000, skewness (SKEW) 1.119
- **Survey satisfaction** (n = 600): mean 7.702, median 8.000, SD (STDEV.S) 1.370, min 4.000, Q1 7.000, Q3 9.000, max 10.000, IQR 2.000, skewness (SKEW) -0.084
- Satisfaction mode 8; frequency: 4: 5, 5: 27, 6: 78, 7: 158, 8: 170, 9: 88, 10: 74
- Visits per week mode 1

Daily transactions by store (mean, median, SD, min, max):

| store | name | region | drive-thru | mean | median | SD | min | max |
|---|---|---|---|---|---|---|---|---|
| S01 | Downtown | Metro | No | 427.5 | 423 | 63.2 | 290 | 632 |
| S02 | University | Metro | No | 453.9 | 446 | 64.0 | 308 | 635 |
| S03 | Riverside | Metro | Yes | 473.9 | 469 | 67.2 | 308 | 678 |
| S04 | Old Town | Metro | No | 396.4 | 391 | 57.8 | 272 | 551 |
| S05 | Maple Grove | Suburban | Yes | 372.4 | 369 | 53.1 | 266 | 541 |
| S06 | Lakeside | Suburban | Yes | 384.5 | 377 | 54.5 | 268 | 534 |
| S07 | Westfield | Suburban | Yes | 361.3 | 357 | 51.0 | 243 | 519 |
| S08 | Cedar Park | Suburban | No | 307.4 | 304 | 44.6 | 218 | 449 |
| S09 | Pine Ridge | Mountain | No | 261.1 | 258 | 34.6 | 187 | 376 |
| S10 | Summit | Mountain | Yes | 285.4 | 280 | 36.8 | 192 | 387 |
| S11 | Aspen Falls | Mountain | No | 253.5 | 251 | 32.7 | 188 | 346 |
| S12 | Timberline | Mountain | Yes | 285.0 | 283 | 37.9 | 198 | 420 |

- Downtown (S01) day with most transactions: 632 on 2025-12-20; z-score of that day 3.24
- Wait outliers by 1.5×IQR rule: upper fence 11.05; count above 3
- Mean daily transactions by day of week: Mon 320.7, Tue 329.3, Wed 333.7, Thu 339.9, Fri 365.1, Sat 408.2, Sun 389.8
- Mean daily transactions by month: 1 387.8, 2 386.7, 3 378.0, 4 359.9, 5 344.9, 6 321.2, 7 310.8, 8 320.4, 9 337.3, 10 357.7, 11 377.0, 12 382.7
- Mean satisfaction by region: Metro 7.01, Mountain 8.36, Suburban 7.83

## Probability and distributions (chapter 5)

- Downtown (S01) daily transactions mean 427.54, SD 63.16. Normal model P(X > 500) = 0.1256 (`=1-NORM.DIST(500,mean,sd,TRUE)`); actual share of days > 500: 45 of 365 = 0.1233
- Normal model P(X < 380) = 0.2258; actual 90 days
- 90th percentile by normal model `NORM.INV(0.9,…)` = 508.5; actual PERCENTILE.INC 0.9 = 513.6
- Empirical rule for S01: within 1 SD 0.685, within 2 SD 0.956, within 3 SD 0.995
- p(recommend) = 0.6783. Of 10 random customers: P(exactly 7) = 0.2639, P(8 or more) = 0.3272, P(5 or fewer) = 0.1899, expected 6.78
- Coupon redemption rate 0.34 (as designed); observed 0.3211. With 20 coupons sent at p=0.34: P(at least 10 redeem) = 0.1032, expected 6.8
- Loyalty member P = 0.4117; P(loyal and recommend) = 0.2817; P(recommend | loyal) = 0.6842; P(recommend | not loyal) = 0.6742

Order type × recommend counts:

| order_type   |   No |   Yes |   All |
|:-------------|-----:|------:|------:|
| Counter      |  125 |   220 |   345 |
| Drive-thru   |   35 |    84 |   119 |
| Mobile       |   33 |   103 |   136 |
| All          |  193 |   407 |   600 |


## Sampling and the CLT (chapter 6)

- Treat the 600 survey spends as a population: μ = 8.475, σ (STDEV.P) = 2.582. Standard error σ/√n: n=5 1.155, n=10 0.816, n=25 0.516, n=100 0.258
- visits_per_week is right-skewed: mean 2.830, σ 2.101, skewness 1.119; SE for n=30: 0.384
- Simulation (10,000 samples, with replacement) of mean visits, n=5: mean of means 2.818, SD of means 0.944, skewness 0.477
- Simulation (10,000 samples, with replacement) of mean visits, n=30: mean of means 2.829, SD of means 0.382, skewness 0.193
- Proportion recommend p = 0.678; SE for n=50: 0.066, n=200: 0.033, n=600: 0.019

## Confidence intervals (chapter 7)

- Mean spend 90% CI: 8.475 ± 0.174 = [8.301, 8.649]; t* = `T.INV.2T(0.10,599)` = 1.6474; `CONFIDENCE.T(0.10,2.5841,600)` = 0.1738
- Mean spend 95% CI: 8.475 ± 0.207 = [8.268, 8.682]; t* = `T.INV.2T(0.05,599)` = 1.9639; `CONFIDENCE.T(0.05,2.5841,600)` = 0.2072
- Mean spend 99% CI: 8.475 ± 0.273 = [8.203, 8.748]; t* = `T.INV.2T(0.01,599)` = 2.5841; `CONFIDENCE.T(0.01,2.5841,600)` = 0.2726
- SE of mean spend = 0.1055
- Recommend proportion 95% CI: 0.6783 ± 0.0374 = [0.6410, 0.7157] (z* 1.960, SE 0.0191)
- Mean spend 95% CI, Metro (n=217): 8.327 [7.968, 8.687]
- Mean spend 95% CI, Mountain (n=190): 8.396 [8.034, 8.759]
- Mean spend 95% CI, Suburban (n=193): 8.719 [8.362, 9.076]
- First 25 responses only: mean spend 9.506, SD 3.022, 95% CI [8.259, 10.754] (t* 2.0639)
- Sample size for ±$0.25 at 95% (σ≈2.58): n = 411; for ±3 percentage points on a proportion with p=0.5: 1068, with p=0.68: 932

## Hypothesis testing (chapter 8)

- H0: μ_wait = 4 vs Ha: μ_wait > 4. n 600, mean 4.448, SD 2.347, SE 0.0958, t = 4.677, df 599, one-sided p = < 0.001 (`T.DIST.RT(t,df)` = 1.8e-06), two-sided p = < 0.001
  - Metro only (n=217): mean wait 5.806, SD 2.314, t = 11.496, two-sided p = < 0.001
  - Mountain only (n=190): mean wait 3.092, SD 1.805, t = -6.939, two-sided p = < 0.001
  - Suburban only (n=193): mean wait 4.257, SD 2.003, t = 1.782, two-sided p = 0.076
- Summit store only (n=53): mean wait 3.192, SD 1.595, t = -3.685, two-sided p = < 0.001
- Spend vs. target $8.25: mean 8.475, t = 2.134, two-sided p = 0.033
- Satisfaction vs. goal 7.5: mean 7.702, SD 1.370, t = 3.607, two-sided p = < 0.001, one-sided (>) p = < 0.001

## Comparing two groups (chapter 9)

- **Daily transactions, promo vs non-promo (all stores, all days)**: promo n=649, mean 388.128, SD 93.745; non-promo n=3731, mean 349.456, SD 86.614. Difference 38.671, SE 3.944, Welch t = 9.806, df = 851.5, two-sided p = < 0.001, 95% CI for difference [30.931, 46.412]. (Excel `T.TEST(...,2,3)` = 1.4e-21.) Cohen's d ≈ 0.428
- **Average ticket, promo vs non-promo**: promo n=649, mean 6.967, SD 0.351; non-promo n=3731, mean 7.246, SD 0.342. Difference -0.279, SE 0.015, Welch t = -18.753, df = 875.0, two-sided p = < 0.001, 95% CI for difference [-0.308, -0.250]. (Excel `T.TEST(...,2,3)` = 3.25e-66.) Cohen's d ≈ -0.805
- **Daily revenue, promo vs non-promo**: promo n=649, mean 2703.039, SD 667.194; non-promo n=3731, mean 2530.766, SD 632.934. Difference 172.273, SE 28.165, Welch t = 6.117, df = 863.1, two-sided p = < 0.001, 95% CI for difference [116.993, 227.553]. (Excel `T.TEST(...,2,3)` = 1.45e-09.) Cohen's d ≈ 0.265
- Promo days: 649 of 4380 store-days

Paired by store, mean daily transactions (promo, non-promo, difference):

| store | promo | non-promo | diff |
|---|---|---|---|
| Downtown | 459.3 | 420.8 | 38.5 |
| University | 498.8 | 446.8 | 52.0 |
| Riverside | 511.1 | 467.5 | 43.6 |
| Old Town | 428.7 | 389.2 | 39.5 |
| Maple Grove | 396.2 | 367.3 | 28.9 |
| Lakeside | 401.2 | 381.8 | 19.4 |
| Westfield | 394.6 | 355.6 | 39.0 |
| Cedar Park | 343.3 | 302.2 | 41.1 |
| Pine Ridge | 288.6 | 257.1 | 31.5 |
| Summit | 306.8 | 281.6 | 25.3 |
| Aspen Falls | 270.4 | 251.1 | 19.4 |
| Timberline | 307.8 | 281.0 | 26.8 |

- Paired t (12 stores): mean diff 33.76, SD diff 10.13, t = 11.549, df 11, two-sided p = < 0.001 (`T.TEST(...,2,1)`); as % of non-promo mean: 9.6%
- Per-store % lift: mean 9.69%, min 5.09%, max 13.61%
- **Coupon test: spend next 30 days**: Coupon n=517, mean 25.750, SD 15.345; Control n=483, mean 21.938, SD 13.619. Difference 3.811, SE 0.916, Welch t = 4.160, df = 995.4, two-sided p = < 0.001, 95% CI for difference [2.013, 5.609]. (Excel `T.TEST(...,2,3)` = 3.46e-05.) Cohen's d ≈ 0.263
- **Coupon test: visits next 30 days**: Coupon n=517, mean 3.391, SD 1.932; Control n=483, mean 3.004, SD 1.817. Difference 0.387, SE 0.119, Welch t = 3.261, df = 997.9, two-sided p = 0.001, 95% CI for difference [0.154, 0.619]. (Excel `T.TEST(...,2,3)` = 0.00115.) Cohen's d ≈ 0.206
- Two-proportion z, share making 4+ visits in 30 days: Coupon 232/517 = 0.4487, Control 172/483 = 0.3561, pooled p 0.4040, z = 2.983, two-sided p = 0.003; 95% CI for difference (unpooled) ±0.0605
- Two-proportion z, share returning at all (1+ visits): Coupon 492/517 = 0.9516, Control 454/483 = 0.9400, z = 0.817, p = 0.414
- **Staff customer rating, trained vs untrained (all roles)**: trained n=63, mean 4.440, SD 0.280; untrained n=41, mean 4.066, SD 0.242. Difference 0.374, SE 0.052, Welch t = 7.226, df = 93.9, two-sided p = < 0.001, 95% CI for difference [0.271, 0.477]. (Excel `T.TEST(...,2,3)` = 1.3e-10.) Cohen's d ≈ 1.428
- **Baristas only, rating trained vs untrained**: trained n=34, mean 4.403, SD 0.294; untrained n=34, mean 4.044, SD 0.244. Difference 0.359, SE 0.065, Welch t = 5.478, df = 63.8, two-sided p = < 0.001, 95% CI for difference [0.228, 0.490]. (Excel `T.TEST(...,2,3)` = 7.77e-07.) Cohen's d ≈ 1.329
- Mean tenure trained 26.5 vs untrained 14.1 months; share trained by role: Barista 0.500, Manager 0.917, Shift Lead 0.750
- **Visits per week, loyalty members vs not**: members n=247, mean 4.401, SD 2.067; non-members n=353, mean 1.731, SD 1.263. Difference 2.670, SE 0.148, Welch t = 18.075, df = 373.5, two-sided p = < 0.001, 95% CI for difference [2.379, 2.960]. (Excel `T.TEST(...,2,3)` = 6.5e-53.) Cohen's d ≈ 1.559
- Pooled (equal-variance) t for coupon spend, for comparison: t = 4.143, p = < 0.001

## ANOVA (chapter 10)

- Satisfaction by region: Metro n=217, mean 7.009, SD 1.284; Mountain n=190, mean 8.358, SD 1.255; Suburban n=193, mean 7.834, SD 1.209
- Grand mean 7.702. SS between 189.26 (df 2), SS within 934.34 (df 597), SS total 1123.60; MS between 94.63, MS within 1.5651; F = 60.46, p = < 0.001 (`F.DIST.RT(F,2,597)` = 1.23e-24); F crit 0.05 = 3.011; eta² = 0.168
- Levene test (center=mean) p = 0.402; largest/smallest SD ratio 1.06

Tukey HSD:

```
  Multiple Comparison of Means - Tukey HSD, FWER=0.05   
========================================================
 group1   group2  meandiff p-adj   lower   upper  reject
--------------------------------------------------------
   Metro Mountain   1.3487    0.0  1.0566  1.6407   True
   Metro Suburban    0.825    0.0  0.5342  1.1158   True
Mountain Suburban  -0.5237 0.0001 -0.8241 -0.2233   True
--------------------------------------------------------
```

- Spend by order type: Counter n=345, mean 8.455, SD 2.643; Drive-thru n=119, mean 8.439, SD 2.436; Mobile n=136, mean 8.557, SD 2.576; F = 0.090, p = 0.914 (no planted effect)
- Wait by order type: Counter mean 5.096, SD 2.333; Drive-thru mean 4.257, SD 2.115; Mobile mean 2.971, SD 1.832; F = 46.64, p = < 0.001

Tukey HSD, wait by order type:

```
    Multiple Comparison of Means - Tukey HSD, FWER=0.05    
===========================================================
  group1     group2   meandiff p-adj  lower   upper  reject
-----------------------------------------------------------
   Counter Drive-thru  -0.8391 0.001 -1.3852  -0.293   True
   Counter     Mobile  -2.1249   0.0  -2.645 -1.6048   True
Drive-thru     Mobile  -1.2858   0.0 -1.9306  -0.641   True
-----------------------------------------------------------
```


## Chi-square (chapter 11)


**order_type × would_recommend**

Observed:

| order_type   |   No |   Yes |
|:-------------|-----:|------:|
| Counter      |  125 |   220 |
| Drive-thru   |   35 |    84 |
| Mobile       |   33 |   103 |

Expected:

| order_type   |     No |    Yes |
|:-------------|-------:|-------:|
| Counter      | 110.98 | 234.02 |
| Drive-thru   |  38.28 |  80.72 |
| Mobile       |  43.75 |  92.25 |

χ² = 6.919, df = 2, p = 0.031 (`CHISQ.TEST` = 0.0314); Cramér's V = 0.107

Row percentages: Counter: No 36.2%, Yes 63.8%; Drive-thru: No 29.4%, Yes 70.6%; Mobile: No 24.3%, Yes 75.7%

**loyalty_member × would_recommend**

Observed:

| loyalty_member   |   No |   Yes |
|:-----------------|-----:|------:|
| No               |  115 |   238 |
| Yes              |   78 |   169 |

Expected:

| loyalty_member   |     No |    Yes |
|:-----------------|-------:|-------:|
| No               | 113.55 | 239.45 |
| Yes              |  79.45 | 167.55 |

χ² = 0.066, df = 1, p = 0.797 (`CHISQ.TEST` = 0.797); Cramér's V = 0.011

Row percentages: No: No 32.6%, Yes 67.4%; Yes: No 31.6%, Yes 68.4%

**region × would_recommend**

Observed:

| region   |   No |   Yes |
|:---------|-----:|------:|
| Metro    |   87 |   130 |
| Mountain |   46 |   144 |
| Suburban |   60 |   133 |

Expected:

| region   |    No |    Yes |
|:---------|------:|-------:|
| Metro    | 69.8  | 147.2  |
| Mountain | 61.12 | 128.88 |
| Suburban | 62.08 | 130.92 |

χ² = 11.862, df = 2, p = 0.003 (`CHISQ.TEST` = 0.00266); Cramér's V = 0.141

Row percentages: Metro: No 40.1%, Yes 59.9%; Mountain: No 24.2%, Yes 75.8%; Suburban: No 31.1%, Yes 68.9%

**region × loyalty_member**

Observed:

| region   |   No |   Yes |
|:---------|-----:|------:|
| Metro    |  124 |    93 |
| Mountain |  116 |    74 |
| Suburban |  113 |    80 |

Expected:

| region   |     No |   Yes |
|:---------|-------:|------:|
| Metro    | 127.67 | 89.33 |
| Mountain | 111.78 | 78.22 |
| Suburban | 113.55 | 79.45 |

χ² = 0.649, df = 2, p = 0.723 (`CHISQ.TEST` = 0.723); Cramér's V = 0.033

Row percentages: Metro: No 57.1%, Yes 42.9%; Mountain: No 61.1%, Yes 38.9%; Suburban: No 58.5%, Yes 41.5%

- Goodness of fit, survey responses by region vs equal (200 each): observed Metro 217, Mountain 190, Suburban 193, χ² = 2.190, df 2, p = 0.335
- Goodness of fit, survey visits by day of week vs uniform: Mon 85, Tue 79, Wed 90, Thu 82, Fri 91, Sat 88, Sun 85, χ² = 1.300, df 6, p = 0.972
- Wait > 5 min × recommend: χ² = 24.744, p = < 0.001; {'No': {False: 91, True: 102}, 'Yes': {False: 278, True: 129}}
  - Counter: mean wait 5.10, % recommend 63.8
  - Drive-thru: mean wait 4.26, % recommend 70.6
  - Mobile: mean wait 2.97, % recommend 75.7

## Correlation and simple regression (chapter 12)

- r(wait, satisfaction) = -0.6257, p = < 0.001, n = 600
- satisfaction = 9.3259 + (-0.3651) × wait. SE slope 0.0186, t = -19.62, p = < 0.001; SE intercept 0.0936; R² = 0.3915; standard error of regression 1.0692; F = 384.78; 95% CI slope [-0.4017, -0.3286]
  - Predict at wait 2: 8.596; 95% CI mean [8.472, 8.720]; 95% prediction interval [6.492, 10.699]
  - Predict at wait 4: 7.865; 95% CI mean [7.778, 7.953]; 95% prediction interval [5.764, 9.967]
  - Predict at wait 8: 6.405; 95% CI mean [6.249, 6.560]; 95% prediction interval [4.299, 8.510]
  - Predict at wait 15: 3.849; 95% CI mean [3.454, 4.244]; 95% prediction interval [1.712, 5.986]
- wait range in data: 0.5 to 12.0

Correlation matrix (survey):

|                 |    age |   visits_per_week |   wait_minutes |   satisfaction |   spend |
|:----------------|-------:|------------------:|---------------:|---------------:|--------:|
| age             |  1     |             0.008 |         -0.04  |          0.03  |   0.155 |
| visits_per_week |  0.008 |             1     |          0.021 |         -0.014 |   0.105 |
| wait_minutes    | -0.04  |             0.021 |          1     |         -0.626 |   0.026 |
| satisfaction    |  0.03  |            -0.014 |         -0.626 |          1     |  -0.042 |
| spend           |  0.155 |             0.105 |          0.026 |         -0.042 |   1     |

- r(age, spend) = 0.1548, p = < 0.001
- Daily sales: r(high_temp_f, transactions) = -0.0601, p = < 0.001; slope -0.302 per °F, R² 0.0036
- Staff: rating = 4.1784 + 0.00527 × tenure; p = < 0.001, R² 0.1061, r = 0.3258
- Residuals wait model: SD 1.068, min -3.143, max 3.413

## Multiple regression (chapter 13)


**Model A, daily transactions**: `transactions ~ C(promo_day) + C(weekend) + C(drive_thru) + seats + high_temp_f` (n = 4380)

| term | coef | SE | t | p | 95% CI |
|---|---|---|---|---|---|
| Intercept | 137.6094 | 4.3934 | 31.32 | < 0.001 | [128.996, 146.223] |
| C(promo_day)[T.Yes] | 36.9265 | 2.4728 | 14.93 | < 0.001 | [32.079, 41.775] |
| C(weekend)[T.Yes] | 60.8607 | 1.9462 | 31.27 | < 0.001 | [57.045, 64.676] |
| C(drive_thru)[T.Yes] | 44.0530 | 1.8267 | 24.12 | < 0.001 | [40.472, 47.634] |
| seats | 6.2388 | 0.0926 | 67.37 | < 0.001 | [6.057, 6.420] |
| high_temp_f | -0.9145 | 0.0506 | -18.07 | < 0.001 | [-1.014, -0.815] |

R² = 0.5716, adjusted R² = 0.5711, F = 1167.11 (df 5, 4374), p(F) = < 0.001, residual SE = 58.134

**Model B, daily transactions with region (Suburban baseline)**: `transactions ~ C(promo_day) + C(weekend) + C(drive_thru) + seats + high_temp_f + C(region, Treatment('Suburban'))` (n = 4380)

| term | coef | SE | t | p | 95% CI |
|---|---|---|---|---|---|
| Intercept | 327.9628 | 3.2901 | 99.68 | < 0.001 | [321.512, 334.413] |
| C(promo_day)[T.Yes] | 32.8241 | 1.3748 | 23.88 | < 0.001 | [30.129, 35.519] |
| C(weekend)[T.Yes] | 60.8475 | 1.0814 | 56.27 | < 0.001 | [58.727, 62.968] |
| C(drive_thru)[T.Yes] | 48.8172 | 1.0797 | 45.21 | < 0.001 | [46.700, 50.934] |
| C(region, Treatment('Suburban'))[T.Metro] | 81.1651 | 1.4570 | 55.71 | < 0.001 | [78.309, 84.022] |
| C(region, Treatment('Suburban'))[T.Mountain] | -83.4623 | 1.3694 | -60.95 | < 0.001 | [-86.147, -80.778] |
| seats | 1.9775 | 0.0674 | 29.35 | < 0.001 | [1.845, 2.110] |
| high_temp_f | -1.5838 | 0.0296 | -53.48 | < 0.001 | [-1.642, -1.526] |

R² = 0.8678, adjusted R² = 0.8676, F = 4099.17 (df 7, 4372), p(F) = < 0.001, residual SE = 32.303

- VIF (Model B predictors): promo_day 1.00, weekend 1.00, drive_thru 1.22, seats 1.91, high_temp_f 1.15, Metro (vs Suburban) 1.98, Mountain (vs Suburban) 1.75

**Model C, satisfaction**: `satisfaction ~ wait_minutes + C(region, Treatment('Suburban')) + C(loyalty_member) + C(order_type)` (n = 600)

| term | coef | SE | t | p | 95% CI |
|---|---|---|---|---|---|
| Intercept | 9.2508 | 0.1427 | 64.81 | < 0.001 | [8.970, 9.531] |
| C(region, Treatment('Suburban'))[T.Metro] | -0.3022 | 0.1130 | -2.68 | 0.008 | [-0.524, -0.080] |
| C(region, Treatment('Suburban'))[T.Mountain] | 0.1409 | 0.1114 | 1.27 | 0.206 | [-0.078, 0.360] |
| C(loyalty_member)[T.Yes] | -0.0558 | 0.0885 | -0.63 | 0.529 | [-0.230, 0.118] |
| C(order_type)[T.Drive-thru] | 0.0580 | 0.1162 | 0.50 | 0.618 | [-0.170, 0.286] |
| C(order_type)[T.Mobile] | -0.0475 | 0.1169 | -0.41 | 0.685 | [-0.277, 0.182] |
| wait_minutes | -0.3287 | 0.0230 | -14.31 | < 0.001 | [-0.374, -0.284] |

R² = 0.4087, adjusted R² = 0.4027, F = 68.32 (df 6, 593), p(F) = < 0.001, residual SE = 1.058

**Model C0, satisfaction on region only**: `satisfaction ~ C(region, Treatment('Suburban'))` (n = 600)

| term | coef | SE | t | p | 95% CI |
|---|---|---|---|---|---|
| Intercept | 7.8342 | 0.0901 | 87.00 | < 0.001 | [7.657, 8.011] |
| C(region, Treatment('Suburban'))[T.Metro] | -0.8250 | 0.1238 | -6.66 | < 0.001 | [-1.068, -0.582] |
| C(region, Treatment('Suburban'))[T.Mountain] | 0.5237 | 0.1279 | 4.10 | < 0.001 | [0.273, 0.775] |

R² = 0.1684, adjusted R² = 0.1657, F = 60.46 (df 2, 597), p(F) = < 0.001, residual SE = 1.251

**Model D, staff rating**: `customer_rating ~ C(completed_training) + tenure_months + C(role, Treatment('Barista'))` (n = 104)

| term | coef | SE | t | p | 95% CI |
|---|---|---|---|---|---|
| Intercept | 3.9934 | 0.0468 | 85.27 | < 0.001 | [3.900, 4.086] |
| C(completed_training)[T.Yes] | 0.3422 | 0.0544 | 6.29 | < 0.001 | [0.234, 0.450] |
| C(role, Treatment('Barista'))[T.Manager] | -0.2462 | 0.1341 | -1.84 | 0.069 | [-0.512, 0.020] |
| C(role, Treatment('Barista'))[T.Shift Lead] | 0.0250 | 0.0773 | 0.32 | 0.747 | [-0.128, 0.178] |
| tenure_months | 0.0053 | 0.0022 | 2.38 | 0.019 | [0.001, 0.010] |

R² = 0.3899, adjusted R² = 0.3652, F = 15.81 (df 4, 99), p(F) = < 0.001, residual SE = 0.256

**Model D0, staff rating on training only**: `customer_rating ~ C(completed_training)` (n = 104)

| term | coef | SE | t | p | 95% CI |
|---|---|---|---|---|---|
| Intercept | 4.0659 | 0.0415 | 97.97 | < 0.001 | [3.984, 4.148] |
| C(completed_training)[T.Yes] | 0.3738 | 0.0533 | 7.01 | < 0.001 | [0.268, 0.480] |

R² = 0.3252, adjusted R² = 0.3186, F = 49.15 (df 1, 102), p(F) = < 0.001, residual SE = 0.266

**Model E, coupon (regression version of the t-test)**: `spend_next_30 ~ C(group)` (n = 1000)

| term | coef | SE | t | p | 95% CI |
|---|---|---|---|---|---|
| Intercept | 21.9385 | 0.6615 | 33.17 | < 0.001 | [20.640, 23.236] |
| C(group)[T.Coupon] | 3.8112 | 0.9199 | 4.14 | < 0.001 | [2.006, 5.616] |

R² = 0.0169, adjusted R² = 0.0159, F = 17.16 (df 1, 998), p(F) = < 0.001, residual SE = 14.537

- Excel `LINEST` note: LINEST returns coefficients in reverse column order.

## Capstone helpers (chapter 14)

- Revenue per store-day, paired by store: mean promo 2673.71, non-promo 2535.91, mean diff 137.79, t = 8.659, p = < 0.001
- Promo days per store per year ≈ 54.1; implied extra revenue per promo day ≈ $137.79 × 54.1 days × 12 stores = $89,428
- Coupon: if each redeemed coupon costs Ridgeline $2.00, cost per coupon customer ≈ $0.68 vs extra spend ≈ $3.81 per customer (revenue, not profit)
- Metro mean wait 5.81 vs others 3.68; cutting Metro waits by 2 minutes implies ≈ 0.73 satisfaction points by the simple slope
