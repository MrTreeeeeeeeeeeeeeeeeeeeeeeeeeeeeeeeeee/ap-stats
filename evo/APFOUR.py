cards=[
('Sampling Dist of x-bar',
'The sampling distribution of x-bar is centered at mu with smaller spread as'
' n increases. Sampling without replacement requires a random sample and n <'
'= 0.10*N. Shape is normal if the population is normal (any n), or roughly n'
'ormal by CLT if n >= 30 (extremely skewed populations may need much larger '
'n).'
),
('t-Distributions',
't-distributions are symmetric, bell-shaped curves centered at 0 with a lowe'
'r peak and heavier tails (more spread) than standard normal, reflecting ext'
'ra uncertainty when estimating unknown sigma with s. Indexed by degrees of '
'freedom (df), the t-curve approaches standard normal as df grows; larger n '
'narrows t-intervals roughly as 1/sqrt(n).'
),
('1-Sample t Conditions',
'For a one-sample t-interval or t-test for mu (df = n - 1), verify: (1) Rand'
'omization: random sample or randomized experiment; (2) 10% condition: n <= '
'0.10*N without replacement (skip for experiments); (3) Sample data: populat'
'ion approx normal, or n >= 30, or if n < 30 the sample shows no strong skew'
'ness or outliers.'
),
('Matched Pairs t Setup',
'For matched pairs (two measurements per unit or paired similar units), subt'
'ract each pair to create one sample of differences and run a one-sample t-i'
'nterval or t-test for population mean difference mu(d). Always state the su'
'btraction order and verify the sample data condition on the list of differe'
'nces.'
),
('Paired vs Two-Sample t',
'Use matched pairs (one-sample t on differences) when observations are depen'
'dent, such as before-and-after measurements on the same units or paired sim'
'ilar subjects. Use a two-sample t procedure for mu1 - mu2 when data come fr'
'om two independent random samples or two randomly assigned treatment groups'
'.'
),
('2-Sample t Conditions',
'For a two-sample t-interval or t-test for mu1 - mu2, verify: (1) two indepe'
'ndent random samples or randomized experiment; (2) 10% condition for both p'
'opulations (skip for experiments); (3) Sample data: both populations approx'
' normal, or both n1, n2 >= 30, or if either < 30 both samples lack strong s'
'kew and outliers.'
),
('2-Sample t df & Claims',
'Technology computes df for two-sample t procedures; df always lies between '
'min(n1 - 1, n2 - 1) and n1 + n2 - 2. For a CI of mu1 - mu2 (or p1 - p2), if'
' 0 is inside the interval there is insufficient evidence of a difference; i'
'f 0 is outside the interval there is sufficient evidence of a difference.'
),
('Picking Inference Tests',
'Match procedure to variable and design: 1 categorical -> 1-prop z; 2 groups'
' categorical -> 2-prop z; two-way table -> chi-square (homogeneity for 2+ p'
'ops/treatments, independence for 1 pop); 1 quantitative or paired -> 1-samp'
'le t; 2 independent quantitative -> 2-sample t.'
),
('Sampling mean diff',
'With independent groups, xbar1-xbar2 centers on mu1-mu2. Add sigma1^2/n1 an'
'd sigma2^2/n2 for variance. Check each group for normality or adequate n. F'
'or paired data, analyze the differences instead.'
),
('Claims about means',
'Check whether the claimed mean falls in your interval. For pairs, state the'
' order of subtraction. An interval entirely below zero suggests a lower mea'
'n for the first measure. An interval spanning zero leaves the direction unc'
'ertain.'
),
]
