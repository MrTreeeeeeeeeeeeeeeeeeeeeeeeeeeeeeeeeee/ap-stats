# AP Stats for TI-84 Evo

Python study and solver tools for the TI-84 Evo, built around the revised 5-unit AP Statistics course (effective Fall 2026). The package has two launchers:

- `APSTATS` — the full five-unit course (56 distinct calculators, 178 cards, and 55 course topics).
- `MIDTERM` — a trimmed semester review built on the same modules (33 calculators and 135 cards across the five midterm sections, with formal inference left out).

> **Exam policy note:** Do not assume stored Python programs are allowed on the AP Exam or classroom tests. College Board and your teacher set the calculator and exam-mode rules, so check before test day.

## Showcase

Captured directly on the [official TI-84 Evo online calculator](https://ti84evo.ti.com/84evo/) running the full 19-file Python package.

| Full-Course Menu (`APSTATS`) | Midterm Edition (`MIDTERM`) |
| :---: | :---: |
| ![APSTATS main menu on TI-84 Evo](screens/evo-home.png)<br>Five revised Fall 2026 units with native Greek (`χ^2`), blue highlight bar, and `2nd` context help. | ![MIDTERM main menu on TI-84 Evo](screens/evo-midterm.png)<br>Focused semester review with 33 calculators and 135 cards across the five midterm sections. |

| Step-by-Step Inference (`1 prop z test`) | Native Greek Notation (`μ`, `σ`, `α`, `χ²`) |
| :---: | :---: |
| ![One-proportion z-test output on TI-84 Evo](screens/evo-z-test.png)<br>Paged solver results (`4/6`) showing `SE`, substituted `z` formula, tail direction, and `p-value`. | ![Native Greek notation prompt on TI-84 Evo](screens/evo-greek.png)<br>Uses native Greek symbols automatically with an in-app toggle to plain words whenever needed. |

| Fall 2026 Course Topic Index | On-Calculator ASCII Plots |
| :---: | :---: |
| ![By course topic menu on TI-84 Evo](screens/evo-topics.png)<br>Browse all 55 CED topics (`3.1`–`3.5` shown) with paired study cards and calculators. | ![ASCII scatterplot on TI-84 Evo](screens/evo-plot.png)<br>Quick scatterplots, residual plots, histograms, dot plots, boxplots, and stem-and-leaf plots. |

| FRQ Sentence Templates | Built-In Self-Check |
| :---: | :---: |
| ![FRQ sentence template on TI-84 Evo](screens/evo-frq.png)<br>48 fill-in-the-blank AP Statistics response templates ready to plug into exam context. | ![Calculator self-check on TI-84 Evo](screens/evo-self-check.png)<br>Verifies the topic index, solvers, math/random modules, and TI key/list APIs on-device. |

More Evo captures: [z-score calculation](screens/evo-z-score.png), [combining independent RV means](screens/evo-means.png), and [combined RV variance](screens/evo-variance.png).

## What Is in the ZIP

Extract the archive into a regular folder before transferring or running anything:

- `evo/` — 19 Python files (`APSTATS.py`, `MIDTERM.py`, and 17 shared modules)
- `Try-APStats.cmd` — Windows shortcut to launch `APSTATS` on your computer (needs Python 3)
- `Coverage.md` — full 55-topic index for `APSTATS`
- `screens/` — TI-84 Evo simulator screenshots and desktop preview images
- `README.md` — this guide

## Install on a TI-84 Evo

### First-time install (or updating from an older build)

1. Unzip the download so the `evo/` folder is extracted on your computer.
2. Open [TI-84 Evo Connect](https://connectevo.ti.com) and connect your calculator (the [Evo Connect User Guide](https://education.ti.com/en/product-resources/eguides/eguide-84-evo/evo-connect-user-guide) covers browser and cable setup).
3. Transfer **all 19** `.py` files inside `evo/` **unchanged**. Do not rename or skip any file, because the modules import each other by exact filename.
4. Open the Python app and run `APSTATS` for the full course or `MIDTERM` for semester review.

### Updating an existing install

If you already installed an earlier build, replace the changed `.py` files from `evo/`—or transfer all 19 `.py` files to stay completely in sync—then exit and reopen the Python app.

### If running `APSTATS` or `MIDTERM` drops straight back to `>>>`

The TI-84 Evo launches scripts by running `from APSTATS import *` or `from MIDTERM import *`. Both launchers call `start()` at import time so the menu opens right away.

If either program drops straight to `>>>` (from an older copy, or from running it a second time in the same Python shell session where Python caches imported modules), do one of two things:

- Type `start()` at `>>>` to open the menu immediately.
- Or exit and reopen the Python app so the calculator clears the cached module (and make sure your `evo/` files are up to date).

## Try It on Your Computer

- **Windows (Python 3 installed):** Double-click `Try-APStats.cmd` for `APSTATS`, or run `python evo/MIDTERM.py` in a terminal from the unzipped folder.
- **macOS / Linux / terminal:** Run `python3 evo/APSTATS.py` or `python3 evo/MIDTERM.py` from the unzipped folder.

## Controls & Native Greek

Both `APSTATS` and `MIDTERM` open straight to their main menu. Screens use up to seven rows with native text, a blue highlight bar, and partial row updates so only changed lines redraw. Number entry uses the same screen and shows the solver name, step number, active formula, prompt, and what you have typed so far.

**Moving through menus and results:**

- **Up / Down** moves the highlight or pages through a result. Multi-page result screens show a page counter (`1/4`) in the title bar.
- **Right / Enter** opens the highlighted item, advances to the next page, or closes the last page.
- **Left** (or **CLEAR** on menus) goes back one screen.
- **2nd** opens help for whatever is highlighted.
- **Desktop terminal:** type `w` (Up), `s` (Down), `a` (Back), `d` (Select), or `h` (Help) and press Enter. Pressing Enter on a blank line also selects.

**Entering numbers and lists:**

- Type digits, `.`, and `(-)` for negative values, then press **Enter** or **Right**. Use decimals for rates and levels (`.95` for 95%, `.05` for 5%).
- **DEL** erases one character (or clears a selected list name). **CLEAR** empties the field. **Left** goes back to edit your previous input, or exits the solver from step 1. If a cross-field check fails (such as `x > n` or reversed bounds), your earlier inputs stay intact so you can fix the entry without starting over.
- **2nd** opens help for that prompt; **Left** closes help without wiping your entry.
- For list prompts, type comma-separated values or press **Down** to pick `L1`–`L6`.
- **Desktop terminal:** enter values directly, type `?` for help, or press Enter on a blank line to go back.

**Native Greek notation:**

Greek symbols (`μ`, `σ`, `α`, `β`, `χ^2`) are on by default whenever the Python build supports them. If a build does not support Unicode Greek, the app automatically falls back to plain words (`mean`, `SD`, `sig level`, `Type II risk`, `chi-square`). Sample statistics always stay `xbar`, `s`, and `phat`/`pHat`.

To switch to plain words for the current session:

- In `MIDTERM`: **Math notation → Use words**
- In `APSTATS`: **Help / how to use → Math notation → Use words**

The setting resets to Greek when you restart the app.

**Quick tip on z-scores:** pick **Find z from x** when you start with a raw score, and **Find x from z** when you start with a standard score. With `μ = 100` and `σ = 15`, `x = 130` gives `z = 2`.

## Midterm Edition (`MIDTERM`)

`MIDTERM` packages **33 calculators** and **135 cards** across five review sections and three reference menus (`Exam & controls` and `Math notation` are on the main menu too):

- **1A Data & graphs** (11 calculators, 14 cards): one-variable stats, frequency table, percentile rank, change units, category percentages, histogram, dot plot, modified boxplot, stem and leaf, compare samples, and missing value, plus SOCS/CUSS, boxplot reading, back-to-back stems, and z-score comparisons.
- **1B Collecting data** (1 calculator, 16 cards): random selection/assignment plus sampling, experimental design, factor combinations, confounding, before-vs-after issues, and ethics.
- **2A Probability** (5 calculators, 12 cards): two-way percentages, and/or/given rules, tree/Bayes reversal, at-least-one probabilities, and binomial trial simulation, plus conditional probability, denominators, and expected counts.
- **2B Distributions** (9 calculators, 15 cards): normal/inverse, z-score/raw value, missing normal input, binomial, discrete distribution, discrete event area, combinations, uniform area (for constant density), and **Add / subtract RVs** directly on the 2B menu. Concept cards cover density curves, normal sketches, discrete vs. continuous variables, binomial wording/traps, raffle net gain, plus conceptual cards on sampling variability and randomization.
- **5 Regression** (7 calculators, 12 cards): fit paired data, fit from summaries, predict `y`, residual, explained variation (`r^2`), scatterplot, and residual plot, plus DUST, how `r` changes, influential points, and reading `R^2` percentages.
- **Filtered reference menus:** **FRQ sentences** (32 cards), **On formula sheet** (8 cards), and **Memorize** (26 cards), all trimmed to the five midterm sections.
- **Exam & controls:** quick breakdown (25 MCQs: Unit 1 / Ch 1–2 at 35–40%, Unit 2 / Ch 3–4 at 30–40%, Unit 5 / Ch 10 at 20–30%; plus 3 FRQs, no inference) and key reminders.

**What is excluded from `MIDTERM`:** all formal inference from Units 3 and 4 (confidence intervals, 1- and 2-sample z/t tests, chi-square tests, sampling-distribution solvers, power, and minimum sample size calculators), plus the `Randomization test` solver. Sampling variability and one-shuffle randomization appear only as concept cards in `2B Distributions`.

### Midterm Example: Adding and Subtracting Independent RVs

Suppose independent random variables `X` and `Y` have `μ X = 50`, `σ X = 3` and `μ Y = 20`, `σ Y = 4`.

1. Open `MIDTERM` → **2B Distributions** → **Add / subtract RVs**.
2. Enter the four prompts in order:
   - `μ X = mean X`: `50`
   - `σ X = SD X`: `3`
   - `μ Y = mean Y`: `20`
   - `σ Y = SD Y`: `4`
3. Read the output:
   - `Mean X+Y = 70`, `Mean X-Y = 30`, `Mean Y-X = -30`
   - For all three: `Var = (3)^2+(4)^2`, `Variance = 25`, `SD = sqrt(Var) = 5`

Independent variances always add, even when you subtract `X - Y` or `Y - X`. Never subtract standard deviations.

## Full Course (`APSTATS`)

`APSTATS` covers all five Fall 2026 AP Statistics units with **56 distinct calculators** (58 menu entries, because `CI to estimate & ME` and `Check a CI claim` appear in both inference units) and **178 cards** (72 unit concept/condition cards, 48 FRQ sentence templates, 20 printed formula-sheet cards, and 38 off-sheet memorize & extra cards).

Each unit also includes **By course topic**. Pick the topic number from your class materials to open its study cards and matching calculators together. [Coverage.md](Coverage.md) lists all 55 topics.

- **Data & study design** (`Solve / show work`, `Concepts & conditions`, `By course topic`): one-variable stats (center, spread, five-number summary, IQR outlier fences, whiskers), frequency tables, percentile rank, unit changes (`Y = a + bX`), category percentages and pie angles, ASCII histogram, dot plot, modified boxplot, stem-and-leaf plot, random selection/assignment, two-sample comparison, and missing value from a mean.
- **Probability & RVs**: normal/inverse normal, z-score/raw value conversion, missing normal input (recover `μ` or `σ`), binomial probabilities, discrete random variable mean/SD, discrete event area, two-way table percentages, general probability rules (`and` / `or` / `given`), tree/Bayes reversal, at-least-one probabilities, binomial simulation, randomization test for difference of means, combinations (`nCr`), and uniform area (optional).
- **Proportions, `χ^2`**: 1-prop and 2-prop z intervals and tests, chi-square tests of independence and homogeneity, sampling distributions for `p-hat` and `p1 - p2`, minimum `n` for a proportion, CI midpoint/margin, checking a CI claim, power-to-beta conversion, numeric power for one proportion, and chi-square right-tail area.
- **Means & paired data**: 1-mean, paired, and 2-mean (Welch) t intervals and tests from summaries or raw data, sampling distributions for `x-bar` and difference of means, t areas and critical values, CI midpoint/margin, checking a CI claim, and planning `n` for a mean (optional).
- **Regression**: LSRL fit from paired data or summary stats (`r`, means, SDs), predicted `y`, residuals, explained variation (`r^2`), and ASCII scatterplots and residual plots.
- **FRQ sentences:** fill-in-the-blank templates where you plug in the problem's population, variables, units, and numbers.
- **On formula sheet:** equations printed on pages 228–229 of the Fall 2026 AP Statistics Course and Exam Description.
- **Memorize & extras:** formulas, conditions, and shortcuts not printed on the formula sheet.

### Required Material vs. Optional Extensions

- **Printed sheet vs. off-sheet:** `On formula sheet` matches pages 228–229 of the Fall 2026 CED. `Memorize & extras` holds what you need to know without the sheet, plus optional tools.
- **Optional extensions:** `Uniform area` (Unit 2) and `Plan n for mean` (Unit 4, normal approximation using a planning SD) are optional. Extra utilities like `Power for one p`, `Randomization test`, and `Missing value` go beyond standard required calculations. Check what your teacher expects.

### Full-Course Example: One-Proportion Z-Test

Test `H0: p = 0.5` against `Ha: p > 0.5` at `α = 0.05` with `x = 55` successes in `n = 100` trials:

1. From `APSTATS`, open **Proportions, χ^2** → **Solve / show work** → **1 prop z test**.
2. Enter each prompt in order:
   - `n = sample size`: `100`
   - `x = success count`: `55`
   - `p0 = claimed rate`: `.5`
   - `Claim direction`: select **Higher** (`Ha: p > p0`)
   - `α = significance`: `.05`
3. Page through the result:
   - Sample proportion: `pHat=55/100 = 0.55`
   - Hypotheses: `H0 p = 0.5`, `Ha p > 0.5`
   - Large-counts check under `H0`: `Expected 50, 50` (`All counts >=10.`)
   - Standard error and z-score: `SE = 0.05`, `z = (0.55 - 0.5) / 0.05 = 1` (`Right tail`)
   - Result: `p-value = 0.1586553`, `α = 0.05`
   - Decision: `p > α. Fail to reject H0. Insufficient evidence for p > 0.5.`

The solver checks expected counts for you, but you still need to define `p` in context and verify random sampling/assignment and the 10% condition (`N >= 10n` when sampling without replacement).

## Reading Results

The ASCII plots use a small text grid, so close points and boxplot markers can overlap. Double-check them against the numeric summary. For chi-square inference, Topic 3.14 calls for expected counts strictly greater than 5; the solver flags an expected count of exactly 5 for review.

## Desktop Layout Previews

The compact previews below come from desktop output styled to match the calculator layout (font metrics and spacing differ slightly from the Evo captures in [Showcase](#showcase)):

![Main menu](screens/home.png) ![Topic index](screens/topics.png)
![Work](screens/work.png) ![Scatterplot](screens/plot.png)
![Test output](screens/test.png) ![FRQ sentence](screens/frq.png)
![Formula reference](screens/formula.png) ![Context help](screens/help.png)

## Calculator Compatibility & Self-Check

You only transfer the 19 Python files in `evo/`. No pip packages or extra libraries are needed on the calculator. The math modules rely only on `sqrt`, `log`, `exp`, and `ceil` from `math`, and simulations use `random` / `randint` or fall back to `urandom.getrandbits` on stripped-down MicroPython builds. SciPy is used only in desktop tests.

In `APSTATS`, open **Help / how to use → Calculator self-check** to check the topic index, solver list and sample normal, t, chi-square, binomial, regression, and random-generator outputs. It also reports whether the optional TI key and list APIs are present, without changing your lists. A passing self-check cannot verify physical keycodes or read permissions for a specific list.

If a calculator list (`L1`–`L6`) cannot be read, enter comma-separated values instead. Keep raw data lists short if memory gets tight. The self-check leaves the study cards unloaded to conserve memory. Restart Python if you run low after browsing several sections.

## Testing & Simulator Scope

The full-course menu, blue selection bar and Greek letters have worked on a physical TI-84 Evo. The automated tests below use simulations. The updated midterm launcher and list import still need confirmation on the calculator.

- **CPython:** automated comparisons against SciPy for distributions, intervals, tests, and regression; menu navigation, input validation, 24-character wrapping, native text/keypad mocks, Greek/plain switching, all **291 full-course routes**, and all **171 midterm routes** (including `from MIDTERM import *` startup and `Add / subtract RVs`).
- **WebAssembly MicroPython:** module loading and solver runs on the WebAssembly port (its heap can grow past the initial size, so it does not enforce a strict ceiling).
- **32-bit MicroPython 1.13 (Windows):** replayed all **291 full-course routes** from the extracted ZIP in one process with a fixed 190 KiB heap.
- **ARM Cortex-M33 emulation (Unicorn + MicroPython 1.13):** double precision with a 190 KiB heap, loading all **19 Python files** directly from `APSTATS-Evo.zip`. Replayed all **291 full-course routes** (`APSTATS`) and all **171 midterm routes** (`MIDTERM`, including `from MIDTERM import *` startup), reproduced the 1-proportion z-test keypad replay, and checked **683 distribution values** against SciPy. This build exposed randomness via `urandom.getrandbits`, which the code supports. It runs over an emulated serial port, not TI firmware.

## Sources

- [TI-84 Evo product specifications](https://education.ti.com/en/products/calculators/graphing-calculators/ti-84-evo)
- [TI-Python module list for the related CE model](https://education.ti.com/html/webhelp/eg_ti84pluscepy/en/content/eg_pythonappprog/m_appendix/m_modcontent560.HTML)
- [TI-Planet's Evo Python measurements](https://tiplanet.org/forum/viewtopic.php?f=41&lang=en&t=27494)
- [AP Statistics Course and Exam Description (Fall 2026 PDF, formula sheet pages 228–229)](https://apcentral.collegeboard.org/media/pdf/ap-statistics-course-and-exam-description.pdf)
- [AP Statistics Future Revisions (College Board)](https://apcentral.collegeboard.org/courses/ap-statistics/future-revisions)
- [TI-84 Evo Connect User Guide (Texas Instruments)](https://education.ti.com/en/product-resources/eguides/eguide-84-evo/evo-connect-user-guide)
