# Computes every statistic the chapters quote and writes reference/case-facts.md.
# Run after generate-case-data.mjs:  python reference/compute-case-facts.py   (needs scipy, statsmodels, pandas)
# Chapters must quote numbers from case-facts.md, never from memory, so the whole book agrees.
import os
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.formula.api as smf
from statsmodels.stats.multicomp import pairwise_tukeyhsd
from statsmodels.stats.outliers_influence import variance_inflation_factor

here = os.path.dirname(os.path.abspath(__file__))
d = lambda f: pd.read_csv(os.path.join(here, "case-data", f), keep_default_na=False, na_values=[""])
stores, sales, survey, raw, staff, coupon = (d(f) for f in ["stores.csv", "daily_sales.csv", "survey.csv", "survey_raw.csv", "staff.csv", "coupon_test.csv"])
survey = survey.merge(stores[["store_id", "store_name", "region", "drive_thru"]], on="store_id")
sales = sales.merge(stores, on="store_id")
sales["weekend"] = sales.day_of_week.isin(["Sat", "Sun"]).map({True: "Yes", False: "No"})
sales["month"] = sales.date.str[5:7].astype(int)

out = []
w = out.append
def h(t): w(f"\n## {t}\n")
def f(x, n=3): return f"{x:.{n}f}"
def p(x): return "< 0.001" if x < 0.001 else f"{x:.3f}"
def desc(s, name):
    q1, q3 = np.percentile(s, [25, 75])  # same as Excel QUARTILE.INC
    w(f"- **{name}** (n = {len(s)}): mean {f(s.mean())}, median {f(s.median())}, SD (STDEV.S) {f(s.std(ddof=1))}, "
      f"min {f(s.min())}, Q1 {f(q1)}, Q3 {f(q3)}, max {f(s.max())}, IQR {f(q3 - q1)}, skewness (SKEW) {f(stats.skew(s, bias=False))}")
def welch(a, b, la, lb, what):
    t = stats.ttest_ind(a, b, equal_var=False)
    df = t.df
    diff = a.mean() - b.mean()
    se = np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))
    tc = stats.t.ppf(0.975, df)
    w(f"- **{what}**: {la} n={len(a)}, mean {f(a.mean())}, SD {f(a.std(ddof=1))}; {lb} n={len(b)}, mean {f(b.mean())}, SD {f(b.std(ddof=1))}. "
      f"Difference {f(diff)}, SE {f(se)}, Welch t = {f(t.statistic)}, df = {f(df, 1)}, two-sided p = {p(t.pvalue)}, 95% CI for difference [{f(diff - tc*se)}, {f(diff + tc*se)}]. "
      f"(Excel `T.TEST(...,2,3)` = {t.pvalue:.3g}.) Cohen's d ≈ {f(diff / np.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2))}")

w("# Case facts (generated, do not edit)\n")
w("Computed by `compute-case-facts.py` from `case-data/`. Quartiles use the same method as Excel's `QUARTILE.INC` / `PERCENTILE.INC`. SDs are sample SDs (`STDEV.S`). Quote these numbers; round in the chapter as AUTHORING.md says.")

# ---------------------------------------------------------------- ch 2 / overview
h("Overview counts (chapters 1–2)")
w(f"- Survey responses by store: " + ", ".join(f"{k} {v}" for k, v in survey.groupby('store_id').size().items()))
w(f"- Survey responses by region: " + ", ".join(f"{k} {v}" for k, v in survey.groupby('region').size().items()))
w(f"- Survey by order type: " + ", ".join(f"{k} {v}" for k, v in survey.order_type.value_counts().items()))
w(f"- Would recommend: {(survey.would_recommend=='Yes').sum()} of {len(survey)}; loyalty members {(survey.loyalty_member=='Yes').sum()}")
w(f"- Daily sales rows {len(sales)}; total revenue ${sales.revenue.sum():,.2f}; total transactions {sales.transactions.sum():,}")
w("- Revenue by store (2025 total): " + ", ".join(f"{r.store_name} ${r.revenue:,.0f}" for r in sales.groupby(['store_id','store_name']).revenue.sum().reset_index().itertuples()))
w(f"- Staff by role: " + ", ".join(f"{k} {v}" for k, v in staff.role.value_counts().items()) + f"; completed training {(staff.completed_training=='Yes').sum()} of {len(staff)}")
w(f"- Coupon test: " + ", ".join(f"{k} {v}" for k, v in coupon.group.value_counts().items()) + f"; redeemed {(coupon.redeemed=='Yes').sum()} of {(coupon.group=='Coupon').sum()} coupon customers")

# ---------------------------------------------------------------- ch 3 prep
h("Data preparation: survey_raw.csv (chapter 3)")
w(f"- Rows {len(raw)} (survey.csv has {len(d('survey.csv'))}); exact duplicate rows: {raw.duplicated().sum()} (duplicated response_ids: {', '.join(raw[raw.duplicated()].response_id)})")
w(f"- Blank age: {raw.age.isna().sum()} rows; blank wait_minutes: {raw.wait_minutes.isna().sum()} rows")
lm = raw.loyalty_member.astype(str)
w(f"- loyalty_member distinct values: " + ", ".join(f"'{k}' {v}" for k, v in lm.value_counts().items()))
w(f"- spend stored as text with '$': {raw.spend.astype(str).str.startswith('$').sum()} rows")
w(f"- order_type distinct values: " + ", ".join(f"'{k}' {v}" for k, v in raw.order_type.value_counts().items()))
w(f"- Effect of dropping blanks: mean age with blanks excluded (raw, deduped) {f(raw.drop_duplicates().age.astype(float).mean())} vs clean {f(survey.age.mean())}")

# ---------------------------------------------------------------- ch 4 describe
h("Describing data (chapter 4)")
desc(sales.transactions, "Daily transactions, all stores")
desc(sales.revenue, "Daily revenue, all stores ($)")
desc(survey.spend, "Survey spend ($)")
desc(survey.wait_minutes, "Survey wait_minutes")
desc(survey.age, "Survey age")
desc(survey.visits_per_week, "Survey visits_per_week")
desc(survey.satisfaction, "Survey satisfaction")
w(f"- Satisfaction mode {survey.satisfaction.mode()[0]}; frequency: " + ", ".join(f"{k}: {v}" for k, v in survey.satisfaction.value_counts().sort_index().items()))
w(f"- Visits per week mode {survey.visits_per_week.mode()[0]}")
w("\nDaily transactions by store (mean, median, SD, min, max):\n")
w("| store | name | region | drive-thru | mean | median | SD | min | max |\n|---|---|---|---|---|---|---|---|---|")
for (sid, name, reg, dt), g in sales.groupby(["store_id", "store_name", "region", "drive_thru"]).transactions:
    w(f"| {sid} | {name} | {reg} | {dt} | {f(g.mean(),1)} | {g.median():.0f} | {f(g.std(ddof=1),1)} | {g.min()} | {g.max()} |")
s01 = sales[sales.store_id == "S01"].transactions
w(f"\n- Downtown (S01) day with most transactions: {s01.max()} on {sales.loc[s01.idxmax(),'date']}; z-score of that day {f((s01.max()-s01.mean())/s01.std(ddof=1),2)}")
w(f"- Wait outliers by 1.5×IQR rule: upper fence {f(np.percentile(survey.wait_minutes,75)+1.5*(np.percentile(survey.wait_minutes,75)-np.percentile(survey.wait_minutes,25)),2)}; count above {(survey.wait_minutes > np.percentile(survey.wait_minutes,75)+1.5*(np.percentile(survey.wait_minutes,75)-np.percentile(survey.wait_minutes,25))).sum()}")
w("- Mean daily transactions by day of week: " + ", ".join(f"{k} {f(v,1)}" for k, v in sales.groupby("day_of_week").transactions.mean().reindex(["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]).items()))
w("- Mean daily transactions by month: " + ", ".join(f"{k} {f(v,1)}" for k, v in sales.groupby("month").transactions.mean().items()))
w("- Mean satisfaction by region: " + ", ".join(f"{k} {f(v,2)}" for k, v in survey.groupby("region").satisfaction.mean().items()))

# ---------------------------------------------------------------- ch 5 probability
h("Probability and distributions (chapter 5)")
m, sd = s01.mean(), s01.std(ddof=1)
w(f"- Downtown (S01) daily transactions mean {f(m,2)}, SD {f(sd,2)}. Normal model P(X > 500) = {f(1-stats.norm.cdf(500,m,sd),4)} (`=1-NORM.DIST(500,mean,sd,TRUE)`); actual share of days > 500: {(s01>500).sum()} of {len(s01)} = {f((s01>500).mean(),4)}")
w(f"- Normal model P(X < 380) = {f(stats.norm.cdf(380,m,sd),4)}; actual {(s01<380).sum()} days")
w(f"- 90th percentile by normal model `NORM.INV(0.9,…)` = {f(stats.norm.ppf(0.9,m,sd),1)}; actual PERCENTILE.INC 0.9 = {f(np.percentile(s01,90),1)}")
w(f"- Empirical rule for S01: within 1 SD {f(((s01-m).abs()<=sd).mean(),3)}, within 2 SD {f(((s01-m).abs()<=2*sd).mean(),3)}, within 3 SD {f(((s01-m).abs()<=3*sd).mean(),3)}")
pr = (survey.would_recommend == "Yes").mean()
w(f"- p(recommend) = {f(pr,4)}. Of 10 random customers: P(exactly 7) = {f(stats.binom.pmf(7,10,pr),4)}, P(8 or more) = {f(1-stats.binom.cdf(7,10,pr),4)}, P(5 or fewer) = {f(stats.binom.cdf(5,10,pr),4)}, expected {f(10*pr,2)}")
w(f"- Coupon redemption rate 0.34 (as designed); observed {f((coupon[coupon.group=='Coupon'].redeemed=='Yes').mean(),4)}. With 20 coupons sent at p=0.34: P(at least 10 redeem) = {f(1-stats.binom.cdf(9,20,0.34),4)}, expected 6.8")
w(f"- Loyalty member P = {f((survey.loyalty_member=='Yes').mean(),4)}; P(loyal and recommend) = {f(((survey.loyalty_member=='Yes')&(survey.would_recommend=='Yes')).mean(),4)}; P(recommend | loyal) = {f((survey[survey.loyalty_member=='Yes'].would_recommend=='Yes').mean(),4)}; P(recommend | not loyal) = {f((survey[survey.loyalty_member=='No'].would_recommend=='Yes').mean(),4)}")
ct = pd.crosstab(survey.order_type, survey.would_recommend, margins=True)
w("\nOrder type × recommend counts:\n\n" + ct.to_markdown() + "\n")

# ---------------------------------------------------------------- ch 6 sampling
h("Sampling and the CLT (chapter 6)")
sp = survey.spend
w(f"- Treat the 600 survey spends as a population: μ = {f(sp.mean())}, σ (STDEV.P) = {f(sp.std(ddof=0))}. Standard error σ/√n: n=5 {f(sp.std(ddof=0)/np.sqrt(5))}, n=10 {f(sp.std(ddof=0)/np.sqrt(10))}, n=25 {f(sp.std(ddof=0)/np.sqrt(25))}, n=100 {f(sp.std(ddof=0)/np.sqrt(100))}")
vw = survey.visits_per_week
w(f"- visits_per_week is right-skewed: mean {f(vw.mean())}, σ {f(vw.std(ddof=0))}, skewness {f(stats.skew(vw,bias=False))}; SE for n=30: {f(vw.std(ddof=0)/np.sqrt(30))}")
rng = np.random.default_rng(1)
for n in [5, 30]:
    means = np.array([rng.choice(vw, n).mean() for _ in range(10000)])
    w(f"- Simulation (10,000 samples, with replacement) of mean visits, n={n}: mean of means {f(means.mean())}, SD of means {f(means.std())}, skewness {f(stats.skew(means))}")
w(f"- Proportion recommend p = {f(pr)}; SE for n=50: {f(np.sqrt(pr*(1-pr)/50))}, n=200: {f(np.sqrt(pr*(1-pr)/200))}, n=600: {f(np.sqrt(pr*(1-pr)/600))}")

# ---------------------------------------------------------------- ch 7 CI
h("Confidence intervals (chapter 7)")
n = len(sp); se = sp.std(ddof=1)/np.sqrt(n)
for cl in [0.90, 0.95, 0.99]:
    tc = stats.t.ppf(1-(1-cl)/2, n-1)
    w(f"- Mean spend {int(cl*100)}% CI: {f(sp.mean())} ± {f(tc*se)} = [{f(sp.mean()-tc*se)}, {f(sp.mean()+tc*se)}]; t* = `T.INV.2T({1-cl:.2f},{n-1})` = {f(tc,4)}; `CONFIDENCE.T({1-cl:.2f},{f(sp.std(ddof=1),4)},{n})` = {f(tc*se,4)}")
w(f"- SE of mean spend = {f(se,4)}")
z = stats.norm.ppf(0.975); sep = np.sqrt(pr*(1-pr)/n)
w(f"- Recommend proportion 95% CI: {f(pr,4)} ± {f(z*sep,4)} = [{f(pr-z*sep,4)}, {f(pr+z*sep,4)}] (z* 1.960, SE {f(sep,4)})")
for reg, g in survey.groupby("region"):
    gs = g.spend; tc = stats.t.ppf(0.975, len(gs)-1); e = tc*gs.std(ddof=1)/np.sqrt(len(gs))
    w(f"- Mean spend 95% CI, {reg} (n={len(gs)}): {f(gs.mean())} [{f(gs.mean()-e)}, {f(gs.mean()+e)}]")
small = survey.spend.iloc[:25]
tc = stats.t.ppf(0.975, 24); e = tc*small.std(ddof=1)/5
w(f"- First 25 responses only: mean spend {f(small.mean())}, SD {f(small.std(ddof=1))}, 95% CI [{f(small.mean()-e)}, {f(small.mean()+e)}] (t* {f(tc,4)})")
w(f"- Sample size for ±$0.25 at 95% (σ≈{f(sp.std(ddof=1),2)}): n = {int(np.ceil((1.96*sp.std(ddof=1)/0.25)**2))}; for ±3 percentage points on a proportion with p=0.5: {int(np.ceil(1.96**2*0.25/0.03**2))}, with p=0.68: {int(np.ceil(1.96**2*pr*(1-pr)/0.03**2))}")

# ---------------------------------------------------------------- ch 8 one-sample t
h("Hypothesis testing (chapter 8)")
wt = survey.wait_minutes
t = stats.ttest_1samp(wt, 4)
w(f"- H0: μ_wait = 4 vs Ha: μ_wait > 4. n {len(wt)}, mean {f(wt.mean())}, SD {f(wt.std(ddof=1))}, SE {f(wt.std(ddof=1)/np.sqrt(len(wt)),4)}, t = {f(t.statistic)}, df {len(wt)-1}, one-sided p = {p(t.pvalue/2)} (`T.DIST.RT(t,df)` = {t.pvalue/2:.3g}), two-sided p = {p(t.pvalue)}")
for reg, g in survey.groupby("region"):
    tt = stats.ttest_1samp(g.wait_minutes, 4)
    w(f"  - {reg} only (n={len(g)}): mean wait {f(g.wait_minutes.mean())}, SD {f(g.wait_minutes.std(ddof=1))}, t = {f(tt.statistic)}, two-sided p = {p(tt.pvalue)}")
sm = survey[survey.store_name == "Summit"].wait_minutes
tt = stats.ttest_1samp(sm, 4)
w(f"- Summit store only (n={len(sm)}): mean wait {f(sm.mean())}, SD {f(sm.std(ddof=1))}, t = {f(tt.statistic)}, two-sided p = {p(tt.pvalue)}")
tt = stats.ttest_1samp(sp, 8.25)
w(f"- Spend vs. target $8.25: mean {f(sp.mean())}, t = {f(tt.statistic)}, two-sided p = {p(tt.pvalue)}")
tt = stats.ttest_1samp(survey.satisfaction, 7.5)
w(f"- Satisfaction vs. goal 7.5: mean {f(survey.satisfaction.mean())}, SD {f(survey.satisfaction.std(ddof=1))}, t = {f(tt.statistic)}, two-sided p = {p(tt.pvalue)}, one-sided (>) p = {p(tt.pvalue/2)}")

# ---------------------------------------------------------------- ch 9 two groups
h("Comparing two groups (chapter 9)")
welch(sales[sales.promo_day=="Yes"].transactions, sales[sales.promo_day=="No"].transactions, "promo", "non-promo", "Daily transactions, promo vs non-promo (all stores, all days)")
welch(sales[sales.promo_day=="Yes"].avg_ticket, sales[sales.promo_day=="No"].avg_ticket, "promo", "non-promo", "Average ticket, promo vs non-promo")
welch(sales[sales.promo_day=="Yes"].revenue, sales[sales.promo_day=="No"].revenue, "promo", "non-promo", "Daily revenue, promo vs non-promo")
w(f"- Promo days: {(sales.promo_day=='Yes').sum()} of {len(sales)} store-days")
ps = sales.pivot_table(index=["store_id","store_name"], columns="promo_day", values="transactions", aggfunc="mean").reset_index()
ps["diff"] = ps.Yes - ps.No
w("\nPaired by store, mean daily transactions (promo, non-promo, difference):\n\n| store | promo | non-promo | diff |\n|---|---|---|---|")
for r in ps.itertuples():
    w(f"| {r.store_name} | {f(r.Yes,1)} | {f(r.No,1)} | {f(r.diff,1)} |")
tp = stats.ttest_rel(ps.Yes, ps.No)
w(f"\n- Paired t (12 stores): mean diff {f(ps['diff'].mean(),2)}, SD diff {f(ps['diff'].std(ddof=1),2)}, t = {f(tp.statistic)}, df 11, two-sided p = {p(tp.pvalue)} (`T.TEST(...,2,1)`); as % of non-promo mean: {f(100*ps['diff'].mean()/ps.No.mean(),1)}%")
ps["pct"] = 100*ps["diff"]/ps.No
w(f"- Per-store % lift: mean {f(ps.pct.mean(),2)}%, min {f(ps.pct.min(),2)}%, max {f(ps.pct.max(),2)}%")
cpn, ctl = coupon[coupon.group=="Coupon"], coupon[coupon.group=="Control"]
welch(cpn.spend_next_30, ctl.spend_next_30, "Coupon", "Control", "Coupon test: spend next 30 days")
welch(cpn.visits_next_30, ctl.visits_next_30, "Coupon", "Control", "Coupon test: visits next 30 days")
x1, n1, x2, n2 = (cpn.visits_next_30 >= 4).sum(), len(cpn), (ctl.visits_next_30 >= 4).sum(), len(ctl)
pp = (x1+x2)/(n1+n2); zz = (x1/n1-x2/n2)/np.sqrt(pp*(1-pp)*(1/n1+1/n2))
w(f"- Two-proportion z, share making 4+ visits in 30 days: Coupon {x1}/{n1} = {f(x1/n1,4)}, Control {x2}/{n2} = {f(x2/n2,4)}, pooled p {f(pp,4)}, z = {f(zz)}, two-sided p = {p(2*(1-stats.norm.cdf(abs(zz))))}; 95% CI for difference (unpooled) ±{f(1.96*np.sqrt(x1/n1*(1-x1/n1)/n1+x2/n2*(1-x2/n2)/n2),4)}")
x1, x2 = (cpn.visits_next_30 > 0).sum(), (ctl.visits_next_30 > 0).sum()
pp = (x1+x2)/(n1+n2); zz = (x1/n1-x2/n2)/np.sqrt(pp*(1-pp)*(1/n1+1/n2))
w(f"- Two-proportion z, share returning at all (1+ visits): Coupon {x1}/{n1} = {f(x1/n1,4)}, Control {x2}/{n2} = {f(x2/n2,4)}, z = {f(zz)}, p = {p(2*(1-stats.norm.cdf(abs(zz))))}")
welch(staff[staff.completed_training=="Yes"].customer_rating, staff[staff.completed_training=="No"].customer_rating, "trained", "untrained", "Staff customer rating, trained vs untrained (all roles)")
b = staff[staff.role=="Barista"]
welch(b[b.completed_training=="Yes"].customer_rating, b[b.completed_training=="No"].customer_rating, "trained", "untrained", "Baristas only, rating trained vs untrained")
w(f"- Mean tenure trained {f(staff[staff.completed_training=='Yes'].tenure_months.mean(),1)} vs untrained {f(staff[staff.completed_training=='No'].tenure_months.mean(),1)} months; share trained by role: " + ", ".join(f"{k} {f(v,3)}" for k, v in staff.groupby('role').completed_training.apply(lambda s: (s=='Yes').mean()).items()))
welch(survey[survey.loyalty_member=="Yes"].visits_per_week, survey[survey.loyalty_member=="No"].visits_per_week, "members", "non-members", "Visits per week, loyalty members vs not")
eq = stats.ttest_ind(cpn.spend_next_30, ctl.spend_next_30, equal_var=True)
w(f"- Pooled (equal-variance) t for coupon spend, for comparison: t = {f(eq.statistic)}, p = {p(eq.pvalue)}")

# ---------------------------------------------------------------- ch 10 ANOVA
h("ANOVA (chapter 10)")
groups = [g.satisfaction.values for _, g in survey.groupby("region")]
F = stats.f_oneway(*groups)
grand = survey.satisfaction.mean()
ssb = sum(len(g)*(g.mean()-grand)**2 for g in groups); ssw = sum(((g-g.mean())**2).sum() for g in groups)
k, N = len(groups), len(survey)
w(f"- Satisfaction by region: " + "; ".join(f"{r} n={len(g)}, mean {f(g.satisfaction.mean())}, SD {f(g.satisfaction.std(ddof=1))}" for r, g in survey.groupby('region')))
w(f"- Grand mean {f(grand)}. SS between {f(ssb,2)} (df {k-1}), SS within {f(ssw,2)} (df {N-k}), SS total {f(ssb+ssw,2)}; MS between {f(ssb/(k-1),2)}, MS within {f(ssw/(N-k),4)}; F = {f(F.statistic,2)}, p = {p(F.pvalue)} (`F.DIST.RT(F,{k-1},{N-k})` = {F.pvalue:.3g}); F crit 0.05 = {f(stats.f.ppf(0.95,k-1,N-k),3)}; eta² = {f(ssb/(ssb+ssw),3)}")
w(f"- Levene test (center=mean) p = {p(stats.levene(*groups, center='mean').pvalue)}; largest/smallest SD ratio {f(max(g.std(ddof=1) for g in groups)/min(g.std(ddof=1) for g in groups),2)}")
tk = pairwise_tukeyhsd(survey.satisfaction, survey.region)
w("\nTukey HSD:\n\n```\n" + str(tk.summary()) + "\n```\n")
groups2 = [g.spend.values for _, g in survey.groupby("order_type")]
F2 = stats.f_oneway(*groups2)
w(f"- Spend by order type: " + "; ".join(f"{r} n={len(g)}, mean {f(g.spend.mean())}, SD {f(g.spend.std(ddof=1))}" for r, g in survey.groupby('order_type')) + f"; F = {f(F2.statistic,3)}, p = {p(F2.pvalue)} (no planted effect)")
groups3 = [g.wait_minutes.values for _, g in survey.groupby("order_type")]
F3 = stats.f_oneway(*groups3)
w(f"- Wait by order type: " + "; ".join(f"{r} mean {f(g.wait_minutes.mean())}, SD {f(g.wait_minutes.std(ddof=1))}" for r, g in survey.groupby('order_type')) + f"; F = {f(F3.statistic,2)}, p = {p(F3.pvalue)}")
w("\nTukey HSD, wait by order type:\n\n```\n" + str(pairwise_tukeyhsd(survey.wait_minutes, survey.order_type).summary()) + "\n```\n")
mm = sales.groupby(["store_id","region"]).transactions.mean().reset_index()

# ---------------------------------------------------------------- ch 11 chi-square
h("Chi-square (chapter 11)")
for a, bcol in [("order_type", "would_recommend"), ("loyalty_member", "would_recommend"), ("region", "would_recommend"), ("region", "loyalty_member")]:
    tab = pd.crosstab(survey[a], survey[bcol])
    chi = stats.chi2_contingency(tab, correction=False)
    w(f"\n**{a} × {bcol}**\n\nObserved:\n\n" + tab.to_markdown() + "\n\nExpected:\n\n" + pd.DataFrame(chi.expected_freq, index=tab.index, columns=tab.columns).round(2).to_markdown()
      + f"\n\nχ² = {f(chi.statistic)}, df = {chi.dof}, p = {p(chi.pvalue)} (`CHISQ.TEST` = {chi.pvalue:.3g}); Cramér's V = {f(np.sqrt(chi.statistic/(tab.values.sum()*(min(tab.shape)-1))))}")
    w("\nRow percentages: " + "; ".join(f"{i}: " + ", ".join(f"{c} {f(100*v,1)}%" for c, v in row.items()) for i, row in tab.div(tab.sum(axis=1), axis=0).iterrows()))
obs = survey.region.value_counts().sort_index()
gf = stats.chisquare(obs)
w(f"\n- Goodness of fit, survey responses by region vs equal (200 each): observed " + ", ".join(f"{k} {v}" for k, v in obs.items()) + f", χ² = {f(gf.statistic)}, df 2, p = {p(gf.pvalue)}")
dow = survey.assign(dow=pd.to_datetime(survey.visit_date).dt.day_name().str[:3]).dow.value_counts().reindex(["Mon","Tue","Wed","Thu","Fri","Sat","Sun"])
gf = stats.chisquare(dow)
w(f"- Goodness of fit, survey visits by day of week vs uniform: " + ", ".join(f"{k} {v}" for k, v in dow.items()) + f", χ² = {f(gf.statistic)}, df 6, p = {p(gf.pvalue)}")
pw = stats.chi2_contingency(pd.crosstab(survey.wait_minutes > 5, survey.would_recommend), correction=False)
w(f"- Wait > 5 min × recommend: χ² = {f(pw.statistic)}, p = {p(pw.pvalue)}; " + str(pd.crosstab(survey.wait_minutes > 5, survey.would_recommend).to_dict()))
for o, g in survey.groupby("order_type"):
    w(f"  - {o}: mean wait {f(g.wait_minutes.mean(),2)}, % recommend {f(100*(g.would_recommend=='Yes').mean(),1)}")

# ---------------------------------------------------------------- ch 12 regression
h("Correlation and simple regression (chapter 12)")
r, pr_ = stats.pearsonr(survey.wait_minutes, survey.satisfaction)
w(f"- r(wait, satisfaction) = {f(r,4)}, p = {p(pr_)}, n = {len(survey)}")
mod = smf.ols("satisfaction ~ wait_minutes", survey).fit()
b0, b1 = mod.params
w(f"- satisfaction = {f(b0,4)} + ({f(b1,4)}) × wait. SE slope {f(mod.bse.iloc[1],4)}, t = {f(mod.tvalues.iloc[1],2)}, p = {p(mod.pvalues.iloc[1])}; SE intercept {f(mod.bse.iloc[0],4)}; R² = {f(mod.rsquared,4)}; standard error of regression {f(np.sqrt(mod.scale),4)}; F = {f(mod.fvalue,2)}; 95% CI slope [{f(mod.conf_int().iloc[1,0],4)}, {f(mod.conf_int().iloc[1,1],4)}]")
for x in [2, 4, 8, 15]:
    pr2 = mod.get_prediction(pd.DataFrame({"wait_minutes": [x]})).summary_frame(alpha=0.05)
    w(f"  - Predict at wait {x}: {f(pr2['mean'].iloc[0],3)}; 95% CI mean [{f(pr2.mean_ci_lower.iloc[0],3)}, {f(pr2.mean_ci_upper.iloc[0],3)}]; 95% prediction interval [{f(pr2.obs_ci_lower.iloc[0],3)}, {f(pr2.obs_ci_upper.iloc[0],3)}]")
w(f"- wait range in data: {wt.min()} to {wt.max()}")
num = survey[["age", "visits_per_week", "wait_minutes", "satisfaction", "spend"]]
w("\nCorrelation matrix (survey):\n\n" + num.corr().round(3).to_markdown() + "\n")
r2, pp2 = stats.pearsonr(survey.age, survey.spend)
w(f"- r(age, spend) = {f(r2,4)}, p = {p(pp2)}")
r3, pp3 = stats.pearsonr(sales.high_temp_f, sales.transactions)
mt = smf.ols("transactions ~ high_temp_f", sales).fit()
w(f"- Daily sales: r(high_temp_f, transactions) = {f(r3,4)}, p = {p(pp3)}; slope {f(mt.params.iloc[1],3)} per °F, R² {f(mt.rsquared,4)}")
ms = smf.ols("customer_rating ~ tenure_months", staff).fit()
w(f"- Staff: rating = {f(ms.params.iloc[0],4)} + {f(ms.params.iloc[1],5)} × tenure; p = {p(ms.pvalues.iloc[1])}, R² {f(ms.rsquared,4)}, r = {f(np.sign(ms.params.iloc[1])*np.sqrt(ms.rsquared),4)}")
res = mod.resid
w(f"- Residuals wait model: SD {f(res.std(ddof=1),3)}, min {f(res.min(),3)}, max {f(res.max(),3)}")

# ---------------------------------------------------------------- ch 13 multiple regression
h("Multiple regression (chapter 13)")
def show(formula, data, title):
    m = smf.ols(formula, data).fit()
    w(f"\n**{title}**: `{formula}` (n = {int(m.nobs)})\n\n| term | coef | SE | t | p | 95% CI |\n|---|---|---|---|---|---|")
    for name in m.params.index:
        ci = m.conf_int().loc[name]
        w(f"| {name} | {f(m.params[name],4)} | {f(m.bse[name],4)} | {f(m.tvalues[name],2)} | {p(m.pvalues[name])} | [{f(ci[0],3)}, {f(ci[1],3)}] |")
    w(f"\nR² = {f(m.rsquared,4)}, adjusted R² = {f(m.rsquared_adj,4)}, F = {f(m.fvalue,2)} (df {int(m.df_model)}, {int(m.df_resid)}), p(F) = {p(m.f_pvalue)}, residual SE = {f(np.sqrt(m.scale),3)}")
    return m
show("transactions ~ C(promo_day) + C(weekend) + C(drive_thru) + seats + high_temp_f", sales, "Model A, daily transactions")
mb = show("transactions ~ C(promo_day) + C(weekend) + C(drive_thru) + seats + high_temp_f + C(region, Treatment('Suburban'))", sales, "Model B, daily transactions with region (Suburban baseline)")
X = pd.DataFrame({"promo_day": (sales.promo_day == "Yes"), "weekend": (sales.weekend == "Yes"), "drive_thru": (sales.drive_thru == "Yes"),
                  "seats": sales.seats, "high_temp_f": sales.high_temp_f,
                  "Metro (vs Suburban)": (sales.region == "Metro"), "Mountain (vs Suburban)": (sales.region == "Mountain")}).astype(float)
X.insert(0, "const", 1.0)
w("\n- VIF (Model B predictors): " + ", ".join(f"{c} {f(variance_inflation_factor(X.values, i),2)}" for i, c in enumerate(X.columns) if c != "const"))
show("satisfaction ~ wait_minutes + C(region, Treatment('Suburban')) + C(loyalty_member) + C(order_type)", survey, "Model C, satisfaction")
show("satisfaction ~ C(region, Treatment('Suburban'))", survey, "Model C0, satisfaction on region only")
show("customer_rating ~ C(completed_training) + tenure_months + C(role, Treatment('Barista'))", staff, "Model D, staff rating")
show("customer_rating ~ C(completed_training)", staff, "Model D0, staff rating on training only")
show("spend_next_30 ~ C(group)", coupon, "Model E, coupon (regression version of the t-test)")
w(f"\n- Excel `LINEST` note: LINEST returns coefficients in reverse column order.")

# ---------------------------------------------------------------- ch 14 capstone
h("Capstone helpers (chapter 14)")
rev = sales.pivot_table(index="store_name", columns="promo_day", values="revenue", aggfunc="mean")
rev["diff"] = rev.Yes - rev.No
tr = stats.ttest_rel(rev.Yes, rev.No)
w(f"- Revenue per store-day, paired by store: mean promo {f(rev.Yes.mean(),2)}, non-promo {f(rev.No.mean(),2)}, mean diff {f(rev['diff'].mean(),2)}, t = {f(tr.statistic)}, p = {p(tr.pvalue)}")
w(f"- Promo days per store per year ≈ {f((sales.promo_day=='Yes').sum()/12,1)}; implied extra revenue per promo day ≈ ${f(rev['diff'].mean(),2)} × {f((sales.promo_day=='Yes').sum()/12,1)} days × 12 stores = ${rev['diff'].mean()*(sales.promo_day=='Yes').sum():,.0f}")
coupon_cost = 2.00
w(f"- Coupon: if each redeemed coupon costs Ridgeline ${coupon_cost:.2f}, cost per coupon customer ≈ ${0.34*coupon_cost:.2f} vs extra spend ≈ ${cpn.spend_next_30.mean()-ctl.spend_next_30.mean():.2f} per customer (revenue, not profit)")
w(f"- Metro mean wait {f(survey[survey.region=='Metro'].wait_minutes.mean(),2)} vs others {f(survey[survey.region!='Metro'].wait_minutes.mean(),2)}; cutting Metro waits by 2 minutes implies ≈ {f(-2*b1,2)} satisfaction points by the simple slope")

open(os.path.join(here, "case-facts.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
print("wrote case-facts.md", len("\n".join(out)), "chars")
