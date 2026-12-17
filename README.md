# AP Stats for TI-84 Evo

A Python study and calculation companion aligned with the revised 5-unit AP Statistics course (effective Fall 2026). It provides step-by-step solvers, concept and condition cards, fill-in-the-blank FRQ templates, and formula references formatted for the calculator's narrow Python console.

> **Exam policy note:** Do not assume user Python programs are permitted on the AP Exam or classroom tests. Calculator rules and exam-mode restrictions are set by College Board and your teacher. Check current policies before test day.

## What Is in the ZIP

Unzip the archive to a regular folder before transferring or running files:

- `evo/` — 18 `.py` program modules (`APSTATS.py` is the entry point)
- `Try-APStats.cmd` — Windows launcher to test the app on your computer (requires Python 3)
- `README.md` — this guide

## Install on a TI-84 Evo

1. Unzip the download so the `evo/` folder is extracted on your computer.
2. Open [TI-84 Evo Connect](https://connectevo.ti.com) and connect your calculator (see the [Evo Connect User Guide](https://education.ti.com/en/product-resources/eguides/eguide-84-evo/evo-connect-user-guide) for browser and cable steps).
3. Transfer **all** `.py` files inside `evo/` **unchanged**. Do not rename or skip any file, because the modules import one another by exact filename.
4. Open the Python app on your calculator and run `APSTATS`.

## Try It on Your Computer

- **Windows (Python 3 installed):** Double-click `Try-APStats.cmd` inside the unzipped folder.
- **macOS / Linux / terminal:** Run `python3 evo/APSTATS.py` from the unzipped folder.

The desktop version automatically uses number menus since `ti_system` is only present on the calculator.

## Controls

When `APSTATS` detects TI keypad and display functions, it offers two control modes. Otherwise it opens number menus automatically.

1. **Set up arrow keys (`1`)** — Prompts you to press five distinct keys: `Up`, `Down`, `Enter`, `Left` (back), and `Help` (any spare key you choose). Pressing a duplicate key cancels key setup and falls back to number menus.
2. **Number menus (`2`)** — Type a key number and press `Enter`:
   - `8` — Up / previous page
   - `2` — Down / next page
   - `6` — Next menu page
   - `4` — Help for the highlighted item
   - `0` — Back / cancel
   - Blank `Enter` — Select / advance / finish

**Entering values:**

- Type probabilities, confidence levels, and `alpha` as decimals (for example, `.95` or `.05`).
- Separate lists of numbers with commas (for example, `12, 15, 19, 21`).
- Type `?` and press `Enter` at any input prompt for a short explanation.
- Leave an input prompt blank and press `Enter` to cancel and return to the menu.

## Browse by topic

Each unit includes **By course topic**. Select the number from your class materials to open its reading and related solvers. The [topic index](Coverage.md) lists all 55 topics. In a list prompt, try L1 through L6 to read an existing calculator list if the OS supports it. Comma-separated values work without list access.

## What Is Inside

The five units include 56 distinct tools and 72 study cards. The reference menus hold 48 FRQ templates, 20 formula-sheet cards and 38 off-sheet cards. Two tools appear in both inference units.

- **1 Data & study design** (`Solve / show work` + `Concepts & conditions`): one-variable stats (center, spread, five-number summary, IQR outlier fences, whiskers), frequency tables, percentile rank, linear unit changes (`Y = a + bX`), category percentages and pie angles, ASCII histogram and dot plot, random selection/assignment, two-sample comparison, and missing value from a mean.
- **2 Probability & RVs** (`Solve / show work` + `Concepts & conditions`): normal/inverse normal, z-score/raw value conversion, binomial probabilities, discrete random variable mean and SD, two-way table percentages, general probability rules (`and` / `or` / `given`), tree/Bayes reversal, at-least-one probabilities, binomial simulation, randomization test for difference of means, combinations (`nCr`), and uniform area (optional).
- **3 Proportions & chi^2** (`Solve / show work` + `Concepts & conditions`): 1-prop and 2-prop z intervals and tests, chi-square tests of independence and homogeneity, sampling distributions for `p-hat` and `p1 - p2`, minimum `n` for a proportion, midpoint/margin from a CI, power-to-beta conversion, power for one proportion, and chi-square right-tail area.
- **4 Means & paired data** (`Solve / show work` + `Concepts & conditions`): 1-mean, paired, and 2-mean (Welch) t intervals and tests from summaries or raw data, sampling distributions for `x-bar` and difference of means, t areas and critical values, midpoint/margin from a CI, and planning `n` for a mean (optional).
- **5 Regression** (`Solve / show work` + `Concepts & conditions`): LSRL fit from paired data or summary stats (`r`, means, SDs), predicted `y`, residuals, explained variation (`r^2`), and ASCII scatterplots and residual plots.
- **FRQ sentences**: fill-in-the-blank response frames where you substitute the problem's population, variables, units, and numbers.
- **On formula sheet**: the equations printed on pages 228–229 of the Fall 2026 AP Statistics Course and Exam Description (shown in ASCII math notation).
- **Memorize & extras**: formulas, conditions, and shortcuts not printed on the formula sheet.

## Required Material vs. Optional Extensions

The app separates required AP Statistics content from extra tools and off-sheet references:

- **Printed formula sheet vs. off-sheet:** `On formula sheet` matches the Fall 2026 CED formula sheet (pages 228–229). `Memorize & extras` holds formulas and condition checks you need to know without the sheet, plus a few optional topics.
- **Optional extensions:** `Uniform area` (Unit 2) and `Plan n for mean` (Unit 4, normal approximation using a planning SD) are optional. Extra utilities such as numeric power calculation (`Power for one p`), `Randomization test`, and `Missing value` go beyond standard required calculations. Check what your teacher covers and expects.

## Worked Example: One-Proportion Z-Test

Suppose you test `H0: p = 0.5` against `Ha: p > 0.5` at `alpha = 0.05` with `x = 55` successes in `n = 100` trials.

1. From the home menu, open **3 Proportions & chi^2** -> **Solve / show work** -> **1 prop z test**.
2. Enter the prompts in order:
   - `Sample size n`: `100`
   - `Successes x`: `55`
   - `Null value`: `.5`
   - `Alternative`: select **Greater than**
   - `Alpha e.g. .05`: `.05`
3. Page through the output:
   - Sample proportion: `pHat = 55/100 = 0.55`
   - Hypotheses: `H0 p = 0.5`, `Ha p > 0.5`
   - Large-counts check under `H0`: `Expected 50, 50` (`All counts >=10.`)
   - Standard error and test statistic: `SE = 0.05`, `z = (0.55 - 0.5) / 0.05 = 1` (right tail)
   - Result: `p-value = 0.1586553`, `alpha = 0.05`
   - Decision: `p > alpha. Fail to reject H0. Insufficient evidence for p > 0.5.`

The solver checks expected counts automatically, but you still need to define `p` in context and verify random sampling/assignment and the 10% condition (`N >= 10n` when sampling without replacement).

## Reading results

The sketches use a small text grid. Close points and boxplot markers may overlap. Use the numerical summaries to check them. For chi-square inference, Topic 3.14 asks for expected counts greater than 5. The program flags an expected count of exactly 5 for review.

## Screen captures

These captures show the running desktop simulation. Calculator font and spacing may vary.

![Main menu](screens/home.png) ![Topic index](screens/topics.png)
![Work](screens/work.png) ![Scatterplot](screens/plot.png)
![Test output](screens/test.png) ![FRQ sentence](screens/frq.png)
![Formula reference](screens/formula.png) ![Context help](screens/help.png)

## Calculator compatibility

You only transfer the 18 Python files in `evo/`. No pip packages or separate libraries are needed on the calculator. The program uses `sqrt`, `log`, `exp` and `ceil` from `math`. Simulations use `random` and `randint` or fall back to `getrandbits` on smaller Python builds. SciPy is used only for desktop testing.

Open **Help / how to use → Calculator self-check** to load the modules and check sample normal, t, chi-square, binomial and regression results, plus the random generator. This also reports whether the optional TI functions are present. It does not change your lists. A pass cannot verify the physical keys or read access to a particular list.

If a list cannot be read, enter comma-separated values. If a key function fails, use the number controls. Keep data lists short if memory is low. The self-check loads every section at once, so restarting the app before a large calculation can help.

## Current Testing Status

Only simulated checks have been run so far:

- **CPython:** automated numeric comparisons against SciPy for distributions, intervals, tests, and regression, plus menu navigation, input validation, and 24-character line-wrapping checks.
- **WebAssembly MicroPython:** full module loading and solver execution on the WebAssembly port. Its memory allocator can grow beyond the initial heap size.
- **32-bit MicroPython 1.13 for Windows:** replayed 291 menu paths from the extracted ZIP in a single process with a fixed 190 KiB heap. This is a compatibility test on a separate interpreter build. TI firmware may use different settings.
- **ARM processor emulation:** Unicorn ran a Cortex-M33 build of MicroPython 1.13 with double precision and a 190 KiB heap. The test loaded all 18 Python files from the ZIP, exercised 291 menu paths and checked 830 distribution results against SciPy. A separate keyboard replay reproduced the worked example. This build exposed the random generator as `urandom.getrandbits`, which the program now supports. The test supplied text input and captured output over an emulated serial port. It did not run TI firmware.

**Not yet verified on physical hardware:** transferring files through Evo Connect, actual on-device memory behavior during long sessions, and real `ti_system` key codes (`wait_key` / `disp_clr`) on a TI-84 Evo. If arrow-key setup behaves unexpectedly on your calculator, restart `APSTATS` and choose `2 Number menus`. If you hit a memory error on hardware, restart `APSTATS` and open the section you need directly.

## Sources

- [TI-84 Evo product specifications](https://education.ti.com/en/products/calculators/graphing-calculators/ti-84-evo)
- [TI-Python module list for the related CE model](https://education.ti.com/html/webhelp/eg_ti84pluscepy/en/content/eg_pythonappprog/m_appendix/m_modcontent560.HTML)
- [TI-Planet's Evo Python measurements](https://tiplanet.org/forum/viewtopic.php?f=41&lang=en&t=27494)

- [AP Statistics Course and Exam Description (Fall 2026 PDF, formula sheet pages 228–229)](https://apcentral.collegeboard.org/media/pdf/ap-statistics-course-and-exam-description.pdf)
- [AP Statistics Future Revisions (College Board)](https://apcentral.collegeboard.org/courses/ap-statistics/future-revisions)
- [TI-84 Evo Connect User Guide (Texas Instruments)](https://education.ti.com/en/product-resources/eguides/eguide-84-evo/evo-connect-user-guide)
