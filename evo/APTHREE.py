cards=[
('Point Estimators & Bias',
'A sample statistic (such as p-hat) is a point estimator of the correspondin'
'g population parameter (such as p). An estimator is unbiased if, on average'
' across repeated samples, its value neither overestimates nor underestimate'
's the true population parameter.'
),
('Sampling Dist of p-hat',
'The sampling distribution of p-hat is centered at p. When sampling without '
'replacement, independence requires a random sample and the 10% condition (n'
' <= 0.10*N). Its shape is roughly normal when expected counts satisfy np >='
' 10 and n(1 - p) >= 10.'
),
('1-Prop z-Interval Conds',
'A one-sample z-interval estimates a single population proportion p. Verify '
'three conditions in context: (1) Randomization: random sample; (2) 10% cond'
'ition: n <= 0.10*N when sampling without replacement; (3) Normality: observ'
'ed successes n*p-hat >= 10 and observed failures n(1 - p-hat) >= 10.'
),
('SE, MOE & Sample Size',
'Standard error estimates sampling SD, quantifying how far a statistic typic'
'ally varies from the parameter. Margin of error (z* times SE) is half the C'
'I width. Higher confidence raises z*, MOE, and width; larger n shrinks widt'
'h roughly as 1/sqrt(n). When solving for required n without a known p-hat, '
'use 0.5.'
),
('CI Level vs Interval',
'A C% confidence interval provides a range of plausible values for p to eval'
'uate a claim; any single computed interval either captures p or does not. T'
'he confidence level C% applies to the procedure: in repeated random samples'
' of size n, about C% of constructed intervals capture the true parameter.'
),
('Hypotheses & Parameters',
'Null hypothesis H0 states the status quo with equality (p = p0); alternativ'
"e Ha states the researcher's claim (<, >, or !=). Always define the populat"
'ion parameter in context (proportion, response variable, population) and ch'
'oose H0 and Ha from the investigative question before analyzing the sample.'
),
('1-Prop z-Test Conds',
'A one-sample z-test tests a claim about population proportion p. Verify thr'
'ee conditions in context: (1) Randomization: random sample; (2) 10% conditi'
'on: n <= 0.10*N without replacement; (3) Normality: expected counts under H'
'0 satisfy n*p0 >= 10 and n(1 - p0) >= 10 (use p0, not p-hat).'
),
('p-Value Meaning',
'Under the null distribution, the p-value is the probability of obtaining a '
'test statistic at least as extreme (in the Ha direction) as the observed va'
'lue, assuming H0 is true. Smaller p-values give stronger evidence for Ha. A'
' large p-value shows lack of evidence for Ha, never proof that H0 is true.'
),
('Test Decisions & Alpha',
'Significance level alpha is the predetermined chance of rejecting a true H0'
'. Explicitly compare p-value to alpha: if p-value <= alpha, reject H0 (conv'
'incing evidence for Ha); if p-value > alpha, fail to reject H0 (not convinc'
'ing evidence for Ha). Write conclusions in context using non-definitive lan'
'guage.'
),
('Type I & Type II Errors',
'A Type I error rejects a true H0 (false alarm), with probability alpha. A T'
'ype II error fails to reject a false H0 (missed effect), with probability 1'
' - power. Weigh real-world consequences before testing: a costly Type I err'
'or calls for smaller alpha; a costly Type II error calls for larger sample '
'size n.'
),
('Power of a Test',
'Power is the probability that a test correctly rejects a false H0 (power = '
'1 - P(Type II)). Holding other factors fixed, power increases and Type II e'
'rror decreases when sample size n increases, standard error decreases, the '
'true parameter is farther from H0, or alpha increases.'
),
('2-Prop z-Interval Conds',
'A two-sample z-interval estimates p1 - p2. Verify three conditions: (1) Ran'
'domization: two independent random samples or a randomized experiment; (2) '
'10% condition: n1 <= 0.10*N1 and n2 <= 0.10*N2 (unnecessary for randomized '
'experiments); (3) Normality: observed successes and failures in both groups'
' are all >= 10.'
),
('2-Prop z-Test Conds',
'A two-sample z-test tests H0: p1 = p2. Verify three conditions: (1) two ind'
'ependent random samples or randomized experiment; (2) 10% for both populati'
'ons (unnecessary for experiments); (3) Normality using the pooled proportio'
'n pc: n1*pc, n1(1 - pc), n2*pc, and n2(1 - pc) are all >= 10.'
),
('Chi-Square Distribution',
'The chi-square statistic sums (observed - expected)^2 / expected across all'
' cells of a two-way table. Chi-square curves take only positive values and '
'are right-skewed, becoming less skewed as df = (rows - 1)(cols - 1) increas'
'es. Chi-square p-values always come from the upper right tail.'
),
('Chi-Sq Homog vs Indep',
'Use a chi-square test for homogeneity to compare the distribution of one ca'
'tegorical variable across two or more independent populations or treatments'
'. Use a chi-square test for independence to test whether two categorical va'
'riables are associated within a single sampled population.'
),
('Chi-Square Conditions',
'For homogeneity or independence, verify: (1) Randomization: one random samp'
'le (independence) or independent random samples / randomized experiment (ho'
'mogeneity); (2) 10% condition when sampling without replacement (skip for e'
'xperiments); (3) Expected counts: every cell expected count must be greater'
' than 5.'
),
('Sampling p1-p2',
'Independent samples give center p1-p2. Add the two sampling variances, then'
' take the square root. Check each expected success and failure count is at '
'least 10 for a normal model. Use population rates here.'
),
('Claim from an interval',
'Values inside the interval are plausible. A value outside gives evidence ag'
'ainst that specific value. For a difference, an entirely positive interval '
'favors group 1. If it spans zero, the direction is uncertain.'
),
('Chi-square cell parts',
'Compute E=row total*column total/N. Each (O-E)^2/E adds to the statistic. T'
'he largest terms show which cells drive the result. Compare observed with e'
'xpected for direction and conditional proportions for context.'
),
]
