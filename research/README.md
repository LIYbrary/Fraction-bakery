# Starting values and named mistakes from public learning data

The app's adaptive rating (in `index.html`: `PRI`, `PSK`, `priOf`, `stepOf`) starts each station from numbers fitted on public datasets, not guesses. Five of the app's named mistakes (`MIS`) were added because the Eedi misconception data shows they are common.

**The raw datasets are not in this repository.** They live in `research/datasets/` on the maintainer's machine, which is listed in `.gitignore`. Only small summary numbers (below and in the JSON files) are kept here.

## Data used

| Dataset | Who | Used for | Licence / terms |
|---|---|---|---|
| **ASSISTments 2009–10 Skill Builder** (corrected, collapsed; [page](https://sites.google.com/site/assistmentsdata/home/2009-2010-assistment-data/skill-builder-data-2009-2010)) | US students, mostly grades 7–8. 275,458 first attempts by 4,217 students | Learning rates (BKT) for every mapped skill; number-line success rate | No licence stated; please cite the page |
| **Eedi NeurIPS 2020 Education Challenge**, task 1/2 ([paper](https://arxiv.org/abs/2007.12061)) | UK pupils. 15.9 million answers; **8,944 pupils aged 11 or under** (born on or after 1 Sept 2008) | Success rates for a typical young pupil, per subject | CC BY-NC-ND 4.0 (non-commercial; no redistributing changed data) |
| **Eedi Mining Misconceptions in Mathematics** (Kaggle) | Multiple-choice questions whose wrong options are labelled with a misconception | Checking the app's named mistakes and adding new ones | Kaggle competition rules |

CodaLab, where the NeurIPS 2020 data was first hosted, was shut down in 2025–26; the maintainer's copy was obtained separately.

## Skill → station mapping

| Key | Source of success rate | Stations |
|---|---|---|
| AS_FRAC | Eedi: Adding and subtracting fractions | add, addwrong, makewhole, addunlike, wpFracLeft |
| MUL_FRAC | Eedi: Multiplying fractions | multw, multfrac, ordScale |
| DIV_FRAC | Eedi: Dividing fractions | divfrac, ordShare |
| ORD_FRAC | Eedi: Ordering fractions | compare, bigpiece, bench, orderF, oddone, estimate, wholes |
| CONV | Eedi: Converting fractions and decimals | todec, common, match |
| ORD_DEC | Eedi: Ordering decimals | cmpdec, orderD, traps, zeros, between |
| AS_DEC | Eedi: Adding and subtracting decimals | dadd, setup, dmake1, ordTill, wpDec, ordChange, wpMoney |
| MD_DEC | Eedi: Multiplying and dividing decimals | decmul, decdiv, times10 |
| ROUND | Eedi: mean of rounding to 10/100 and to decimal places | round |
| NUMLINE | ASSISTments: Number line (Eedi has no matching subject) | fline, fline2, line |
| EQUIV | Eedi: Equivalent fractions | equiv |
| SIMP | Eedi: Simplifying fractions | simplify |
| MIXED | Eedi: Mixed numbers and improper fractions | mixed, mixconv |
| FRACAMT | Eedi: Fractions of an amount | set, whole, wpFrac |
| PLACE | Eedi: Place value | place, expand, truth |
| MONEY | Eedi: Basic money | money |

50 of 58 stations are mapped. Still unmapped (start at the 72% target): name, build, fair, cutpie, jugF, jugD, ordCake, ordScoop.

## Fitted numbers

**Eedi, success rate for a median pupil aged 11 or under** (Rasch model on all 15.9M answers, question difficulty and pupil ability fitted together; `fit_eedi.py`, full numbers in `eedi_priors.json`):

| Subject | Questions | Answers (all / young) | Success, young median pupil |
|---|---|---|---|
| Place value | 873 | 524,875 / 115,307 | 0.80 |
| Basic money | 269 | 93,180 / 21,773 | 0.80 |
| Add/subtract decimals | 149 | 95,884 / 6,350 | 0.76 |
| Ordering decimals | 164 | 94,263 / 9,515 | 0.75 |
| Rounding to 10/100 | 238 | 188,487 / 40,591 | 0.74 |
| Mixed numbers and improper fractions | 139 | 101,079 / 9,497 | 0.74 |
| Equivalent fractions | 218 | 166,202 / 27,709 | 0.72 |
| Multiply/divide decimals | 225 | 123,015 / 6,204 | 0.71 |
| Fractions to decimals | 323 | 259,799 / 24,236 | 0.70 |
| Simplifying fractions | 133 | 102,757 / 7,195 | 0.69 |
| Add/subtract fractions | 376 | 278,296 / 34,523 | 0.69 |
| Fractions of an amount | 563 | 316,150 / 27,407 | 0.67 |
| Multiplying fractions | 217 | 177,196 / 13,673 | 0.65 |
| Rounding to decimal places | 113 | 81,936 / 4,179 | 0.64 |
| Ordering fractions | 219 | 148,077 / 22,658 | 0.64 |
| Dividing fractions | 147 | 123,818 / 10,045 | 0.64 |

**ASSISTments, Bayesian Knowledge Tracing per skill** (`fit_assistments.py`, `assistments_priors.json`): L0 = chance already known, T = chance of learning it after each problem, G = guess, S = slip.

| Key | Answers | Students | BKT L0 | T | G | S |
|---|---|---|---|---|---|---|
| AS_FRAC | 11,334 | 1,353 | 0.75 | 0.10 | 0.10 | 0.20 |
| MUL_FRAC | 5,547 | 783 | 0.55 | 0.14 | 0.35 | 0.20 |
| DIV_FRAC | 4,029 | 724 | 0.75 | 0.18 | 0.10 | 0.20 |
| ORD_FRAC | 6,117 | 838 | 0.75 | 0.10 | 0.35 | 0.10 |
| CONV | 18,740 | 1,225 | 0.65 | 0.02 | 0.35 | 0.20 |
| ORD_DEC | 7,317 | 942 | 0.65 | 0.10 | 0.35 | 0.10 |
| AS_DEC | 4,320 | 665 | 0.65 | 0.06 | 0.15 | 0.15 |
| MD_DEC | 1,970 | 348 | 0.85 | 0.10 | 0.30 | 0.10 |
| ROUND | 951 | 229 | 0.65 | 0.26 | 0.25 | 0.15 |
| NUMLINE | 1,895 | 167 | 0.65 | 0.06 | 0.30 | 0.30 |

Number line success rate (ASSISTments, median student): 0.44. Keys with no ASSISTments match use a learning rate of 0.10.

## Named mistakes and the misconception data

`eedi_misconceptions.py` counts how many wrong answer options carry each misconception label in fraction, decimal, place value and rounding questions.

**Already in the app and confirmed common:** adding numerators and denominators (14 + 13 for subtraction → `addden`), decimal point in the wrong place (18 → `place`), rounding the wrong way (32 + 13 → `roundway`), zeros as place holders (10 → `zero`), lining digits up wrongly (5 + 4 + 4 → `align`), bigger denominator means bigger fraction (5 → `denbig`), mixed-number mix-ups (8 → `mixforgot`).

**Added from the data**, each with a detector at the station where it shows up:

| New tag | Misconception (Eedi labels, distractor count) | Station | Detected when the answer is… |
|---|---|---|---|
| `roundacc` | Rounds too much / too little (21 + 18) | round | rounded to the other place, or not rounded |
| `carry` | Does not carry / borrow (8 + 4) | dadd | the column-by-column result with no carrying or borrowing |
| `nocommon` | Does not find a common denominator (9) | addunlike | tops combined over one of the original bottoms (or their product or LCM) |
| `partwhole` | Confuses the part and the whole (4) | whole, set | the fraction applied the wrong way round |
| `fracdec` | Fraction → decimal by copying digits (10 + 5 + 4) | todec, common | 0.n, 0.d, n.d or 0.nd |

## How the app uses the numbers

- **Starting rating.** The first time a child opens a station, the app makes a batch of problems, takes the middle difficulty, and sets the rating so that problem has the station's success rate.
- **Step size.** Rating moves by 0.15 + T per answer (between 0.15 and 0.4). The first ~20 answers on a station use up to 3× that step, so the rating settles quickly.
- Problems are chosen near 72% expected success (60% after repeated named mistakes).

## Checks

- **Simulated students.** The app script was run in QuickJS with a stub page. Weak and strong simulated students (1.5 below / above the starting rating) answered 40 problems on 10 stations; ratings ended close to the simulated ability and predicted success was close to actual accuracy.
- **Mistake detectors.** On hundreds of generated problems, each new detector tagged the planted wrong answer every time, and the existing `addden` tag still fires first where it applies. Detectors run only on wrong answers.

## Limits

- Eedi pupils are UK pupils on a multiple-choice platform; ASSISTments students are older and type answers. Only relative difficulty is borrowed; each child's own answers take over after a few problems.
- The mapping from dataset subjects to stations is by hand and approximate.
- Some stations have no easy enough problems for a very weak student, so expected success there can stay below target.

To refit: `python fit_assistments.py <skill_builder.csv> out.json`; `python fit_eedi.py <neurips2020/data folder> out.json`; `python eedi_misconceptions.py <kaggle folder>`.
