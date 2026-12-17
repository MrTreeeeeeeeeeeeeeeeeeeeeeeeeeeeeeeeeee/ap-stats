from APUI import menu,show,symbol_menu,ask,solve,Cancel,row,fmt,check
from math import sqrt
from APRUN import browse,library,equations
from APTOOLS import tools

names=["1A Data & graphs","1B Collecting data","2A Probability","2B Distributions","5 Regression","FRQ sentences","On formula sheet","Memorize","Exam & controls","Math notation","Quit"]
tips=["Describe and compare distributions. Check outliers, percentiles and changes of units.",
"Choose samples and design experiments. Explain bias, confounding and scope.",
"Use tables, conditional probabilities, tree diagrams and simulation.",
"Normal and binomial models, discrete variables and simulated distributions.",
"Fit a line, make predictions and interpret residuals and computer output.",
"Choose a response and replace brackets with your variables, numbers and units.",
"Midterm equations from the AP reference sheet.",
"Rules and shortcuts for the five review packets.",
"See the exam breakdown and calculator keys.",
"Switch between Greek letters and words.","Close the midterm guide."]

# The order follows the five Classroom packets, not the full course menu.
codes=["D0 D1 D2 D3 D4 D5 G0 G3 G4 D7 X6","D6",
 "C0 P3 P4 P8 P5","P0 P10 P11 P1 P2 P12 P9 X2",
 "R0 R1 R2 R3 X5 G1 G2"]
def solvers(g):
 pool=tools[[0,0,1,1,4][g]]
 return [(t[0],"Flat density. Enter the distribution endpoints, then the interval to shade.",code) if code=="X2" else t for code in codes[g].split() for t in pool if t[2]==code]

def combine(code):
 # Separate draws, not two copies of the same observation.
 x=ask("mu X = mean X")
 a=ask("sigma X = SD X","","Nonnegative standard deviation of X.")
 check(a>=0,"SD cannot be negative")
 y=ask("mu Y = mean Y")
 b=ask("sigma Y = SD Y","","Nonnegative standard deviation of Y.")
 check(b>=0,"SD cannot be negative")
 s="Independent X and Y\n"
 s+=row("Mean X+Y",x+y)+row("Mean X-Y",x-y)+row("Mean Y-X",y-x)
 s+="For all three:\nVar = ("+fmt(a)+")^2+("+fmt(b)+")^2\n"
 v=a*a+b*b
 return s+row("Variance",v)+row("SD = sqrt(Var)",sqrt(v))+"Independent variances add even for differences. Do not subtract SDs."

def cards(g):
 if g==0:
  return library(0)[2:11]+[
   ('SOCS / CUSS', 'SOCS: shape, outliers, center, spread. CUSS: center, unusual features, shape, spread. Name the variable and units. Include clusters and gaps. Use actual values when comparing groups.'),
   ('Boxplot types', 'Regular whiskers end at min and max. Modified whiskers reach the most extreme observed values inside the fences. Plot outliers separately. The fences themselves are not whisker endpoints.'),
   ('Back-to-back stems', 'Use one common column of stems. Order leaves outward from each stem on both sides. Label each group and include a key with units. Repeat leaves for repeated values.'),
   ("Read a boxplot","Each quartile contains about 25% of observations. A longer segment means more spread, not more people. A boxplot alone cannot show peaks or the exact mean."),
   ("Compare two z-scores","Use each group's own mean and SD. The larger z is higher relative to its group. If lower times are better, the smaller z is better. Compare absolute z for distance from average.")]
 if g==1:
  return [library(0)[0]]+library(0)[11:]+[
   ('Factor combinations', 'A treatment specifies one level of every factor. Crossing 2 diets with 3 exercise plans gives 6 treatments. Replication means several independent units per treatment.'),
   ('Control vs confounding', 'An extraneous variable can affect the response. If its values systematically differ between treatments, it can confound the comparison. Hold it fixed or block on it.'),
   ('Before vs after', 'Comparing this year with last year mixes a treatment effect with possible changes over time. Randomly assign comparable units to treatment and control during the same period.'),
   ("Design checklist","Name experimental units, factors, levels, treatments and measured response. Describe random allocation, hold other conditions fixed, replicate and compare the same response across groups."),
   ("Ethical collection","Get informed consent, allow withdrawal, minimize harm and protect privacy. Use neutral wording and avoid revealing individual responses.")]
 if g==2:
  a=library(1)
  return a[:7]+[a[13],
   ('Tree without repeats', 'Label branches with conditional probabilities. After a draw without replacement reduce the total by one and reduce the chosen category by one. Multiply along each path, then add disjoint paths.'),
   ('Probability symbols', 'A given B restricts attention to B. A and B is the overlap. A or B includes both. A only = P(A)-P(A and B). Neither = 1-P(A or B). Exactly one = P(A or B)-P(A and B).'),
   ("Find the denominator","Joint: divide a cell by the grand total. Given B: divide the overlap by the B total only. Compare the same outcome within each group. Use proportions if group sizes differ."),
   ("Expected count","If A and B are independent, expected overlap = total*P(A)*P(B), or row total times column total divided by grand total. A count is not a percent.")]
 if g==3:
  return library(1)[7:13]+[
   ('Read a density curve', 'Area totals 1. The median splits area in half. The mean is the balance point, pulled toward a long tail. The mode is a peak. A continuous variable has zero probability at one exact point.'),
   ('Density shapes', 'Flat density means equal-width intervals are equally likely. High salaries can give a long right tail. An easy test can bunch scores high with a long left tail. A normal model is symmetric and bell-shaped.'),
   ('Normal sketch', 'Draw a bell curve. Mark the mean and cutoff values on the horizontal axis, shade the requested area, then show the probability statement and normal calculation. For an upper p tail use left area 1-p.'),
   ('Discrete or continuous', 'A count has separate possible values. A measurement can take any value in an interval. A category such as a card suit is neither kind of numerical random variable.'),
   ('Binomial traps', 'Stopping at the first success gives no fixed n. Sampling without replacement changes p. A small sample (at most 10% of the population) can make independence a reasonable approximation.'),
   ("Bigger samples","Simulate many samples of the same size. Plot one proportion per sample. With independent draws, center = p and SD = sqrt(p*(1-p)/n). Quadrupling n halves SD without shifting the center."),
   ("One randomization","Keep the responses fixed. Shuffle treatment labels, preserving group sizes. Compute the same difference in the original order. This gives ONE dot. Repeat for the distribution."),
   ("Raffle net gain","Subtract ticket cost from each prize, including zero. Combine equal outcomes. Multiply each net gain by its probability and add. A fair game has expected net gain zero."),
   ("Binomial wording","At most k includes k. Fewer than k ends at k-1. At least k = 1-P(X<=k-1). More than k = 1-P(X<=k). For an interval include only allowed integer counts.")]
 if g==4:
  return library(4)+[
   ('DUST in context', 'Direction, unusual features, strength and type (form). Name both variables. Look for clusters and outliers. Strength describes how tightly points follow the pattern.'),
   ('How r changes', 'Swapping x and y leaves r unchanged. Adding a constant or multiplying by a positive number leaves r unchanged. Negating just one variable flips its sign. A strong curve may have r near zero.'),
   ("Influential points","An extreme x has high leverage. A large vertical gap means a large residual. A point is influential if removing it substantially changes the fitted line."),
   ("Read a percent","If R-sq is 91.23%, use 0.9123 under the square root to recover r. Use the slope's sign. This percent describes variation in y, not the percent of accurate predictions.")]
 if g==5:
  a=library(5)
  return a[2:16]+a[27:40]+[
   ("Justify a claim","[Claim] is [supported/not supported] because [number with units] compared with [benchmark] shows [meaning in context]."),
   ("Interpret residual SD","Actual [response] values typically differ from predictions based on [x] by about [s] [response units]."),
   ("Compare probabilities","Among [group A], [a/b] = [%] had [outcome], compared with [c/d] = [%] among [group B]. This suggests [association in context]."),
   ("Binomial setup","Let X count [success] in [n] trials. Trials are independent because [reason], with two outcomes and constant p=[p]. X is binomial(n,p). P([event]) = [work] = [answer]."),
   ("Normal area","Let X be [variable]. Using a normal model with mean [m] and SD [s], P([bounds]) = [area]. About [percent] of [population] fall [in range with units].")]
 if g==6:return library(6)[:8]
 a=library(7)
 return a[:16]+a[32:]+[
  ("Sum or difference","Mean(X+Y)=mean X+mean Y. Mean(X-Y)=mean X-mean Y. If independent, SD for either is sqrt(SD(X)^2+SD(Y)^2). Means combine even without independence."),
  ("Copies vs scaling","For n independent draws with the same distribution, total mean=n*mu, SD=sqrt(n)*sigma. Multiplying ONE draw by n gives SD=n*sigma for positive n."),
  ("Simulation estimate","Estimated P(event) = runs meeting the condition / total runs. Count one result per run, even when a run uses many draws."),
  ("Expected frequency","Expected count = n*p. For independent categories use row total * column total / grand total.")]

def start():
 g=0
 while True:
  g=menu("AP STATS MIDTERM",names,tips,g)
  if g<0 or g==10:return
  try:
   if g==9:symbol_menu()
   elif g==8:show("Midterm guide","25 MCQs: Unit 1 (Ch 1-2) 35-40%, Unit 2 (Ch 3-4) 30-40%, Unit 5 (Ch 10) 20-30%. Three FRQs. No inference.\nShow the setup, substitute values, then interpret in context.\nUp/down move. Enter or right opens. Left backs up. 2nd gives help. DEL erases. CLEAR resets input. Down opens lists.")
   elif g>=5:browse(names[g],cards(g))
   else:
    j=0
    while True:
     labels=["Solve / show work","Concepts & examples"]
     helptext=[tips[g],"Review definitions and common question types."]
     if g==3:
      labels.append("Add / subtract RVs")
      helptext.append("Enter mean and SD for each of two independent random variables. Get X+Y, X-Y and Y-X.")
     j=menu(names[g],labels,helptext,j)
     if j<0:break
     if j==2:
      equations["M0"]="SD = sqrt(SDx^2+SDy^2)"
      try:show(labels[j],solve(combine,"M0",labels[j]))
      except Cancel:pass
      except (ValueError,OverflowError) as e:show("Check inputs",str(e))
     else:browse(names[g],cards(g) if j else solvers(g))
  except ImportError as e:show("Missing module",str(e)+" Transfer the AP Stats files.")
  except MemoryError:show("Memory","Restart and open this section first.")

# The Evo launches programs with "from MIDTERM import *".
start()
