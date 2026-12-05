# Starting values from public learning data

The app's adaptive rating (in `index.html`, `PRI`, `PSK`, `priOf`, `stepOf`) starts each station from numbers fitted on a public dataset, not guesses.

## Data used

**ASSISTments 2009–10 Skill Builder, corrected and collapsed** (`skill_builder_data_corrected_collapsed.csv`, 64 MB), from the
[ASSISTments data page](https://sites.google.com/site/assistmentsdata/home/2009-2010-assistment-data/skill-builder-data-2009-2010).
The maintainers ask that work using it cite that page. No licence is stated there. Only summary numbers (below) are kept in this repo, not the data.

US middle-school students (mostly grades 7–8) using an online maths tutor. Only first attempts on original problems were used: 275,458 answers from 4,217 students.

Not used yet:
- **Eedi NeurIPS 2020** ([page](https://eedi.com/projects/neurips-education-challenge), [paper](https://arxiv.org/abs/2007.12061)): CC BY-NC-ND 4.0, needs a CodaLab account.
- **Eedi Mining Misconceptions** (Kaggle): needs a Kaggle login and accepting the competition rules.

## Skill → station mapping

| ASSISTments skill | Key | Stations |
|---|---|---|
| Addition and Subtraction Fractions | AS_FRAC | add, addwrong, makewhole, addunlike, wpFracLeft |
| Multiplication Fractions | MUL_FRAC | multw, multfrac, set, ordScale |
| Division Fractions | DIV_FRAC | divfrac, ordShare |
| Ordering Fractions | ORD_FRAC | compare, bigpiece, bench, orderF, oddone, estimate, wholes |
| Conversion of Fraction Decimals Percents | CONV | todec, common, match |
| Ordering Positive Decimals | ORD_DEC | cmpdec, orderD, traps, zeros, between |
| Addition and Subtraction Positive Decimals | AS_DEC | dadd, setup, dmake1, ordTill, wpDec, money, ordChange, wpMoney |
| Multiplication and Division Positive Decimals | MD_DEC | decmul, decdiv, times10 |
| Rounding | ROUND | round |
| Number Line | NUMLINE | fline, fline2, line |

No good match (they start at the 72% target): name, build, fair, wholes-style shading, whole, equiv, simplify, mixed, mixconv, place, expand, truth, cutpie, jugF, jugD, ordCake, ordScoop, wpFrac.
"Equivalent Fractions" exists in the data but has only 15 answers, too few to use.

## What was fitted (`fit_assistments.py`)

1. **Rasch model** on all skills: P(right) = sigmoid(ability − difficulty). This separates how hard a skill is from how able its students were. From it, `p_avg_student` is the chance that a typical (median) student gets that skill right.
2. **Bayesian Knowledge Tracing** per mapped skill (grid search): L0 = chance already known, T = chance of learning it after each problem, G = guess, S = slip.

| Key | Answers | Students | Typical student success | BKT L0 | T | G | S |
|---|---|---|---|---|---|---|---|
| AS_FRAC | 11,334 | 1,353 | 0.70 | 0.75 | 0.10 | 0.10 | 0.20 |
| MUL_FRAC | 5,547 | 783 | 0.64 | 0.55 | 0.14 | 0.35 | 0.20 |
| DIV_FRAC | 4,029 | 724 | 0.67 | 0.75 | 0.18 | 0.10 | 0.20 |
| ORD_FRAC | 6,117 | 838 | 0.81 | 0.75 | 0.10 | 0.35 | 0.10 |
| CONV | 18,740 | 1,225 | 0.71 | 0.65 | 0.02 | 0.35 | 0.20 |
| ORD_DEC | 7,317 | 942 | 0.77 | 0.65 | 0.10 | 0.35 | 0.10 |
| AS_DEC | 4,320 | 665 | 0.63 | 0.65 | 0.06 | 0.15 | 0.15 |
| MD_DEC | 1,970 | 348 | 0.77 | 0.85 | 0.10 | 0.30 | 0.10 |
| ROUND | 951 | 229 | 0.73 | 0.65 | 0.26 | 0.25 | 0.15 |
| NUMLINE | 1,895 | 167 | 0.44 | 0.65 | 0.06 | 0.30 | 0.30 |

Full numbers: `assistments_priors.json`. To refit: `python fit_assistments.py skill_builder.csv out.json`.

## How the app uses them

- **Starting rating.** The first time a child opens a station, the app makes a batch of problems, takes the middle difficulty, and sets the rating so that problem has the fitted "typical student" success rate.
- **Step size.** Rating moves by 0.15 + T per answer (between 0.15 and 0.4), so fast-learned skills update faster. The first ~20 answers on a station use up to 3× that step, so the rating settles quickly.
- Problems are still chosen near 72% expected success (60% after repeated named mistakes).

## Checked by simulation

The app script was run in QuickJS with a stub page, and simulated weak and strong students (1.5 below / above the starting rating) answered 40 problems on 10 stations.
Ratings ended within about 0.3 of the simulated ability on most stations, and predicted success was close to actual accuracy.
A missed problem with a named mistake came back as a "Quick review" three problems later.

## Limits

- ASSISTments students are older (grades 7–8) and its problems differ from the app's. Only the relative difficulty between skills is borrowed; each child's own answers take over after a few problems.
- The mapping is by hand and approximate (for example, money and change stations borrow "Addition and Subtraction Positive Decimals").
- Some stations have no easy problems for a very weak student, so expected success there can stay below target.
