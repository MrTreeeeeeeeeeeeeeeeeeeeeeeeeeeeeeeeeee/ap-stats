cards=[
('Investigative Q (Test)',
'Is there convincing statistical evidence that [parameter of variable] for ['
'population] is [greater than / less than / different from] [null value or p'
'op 2 parameter]?'
),
('Investigative Q (CI)',
'What is a plausible interval of values for the [population proportion / mea'
'n] of [variable] for [population]?'
),
('Describe Quantitative',
'The distribution of [variable] for [group] is [shape], centered around a [m'
'edian/mean] of [val] [units], with a [IQR/SD/range] of [val] [units], and ['
'describe outliers/gaps/clusters or state no unusual features].'
),
('Compare Quantitative',
'[Variable] for [group A] has a [higher/lower] center ([stat A] vs [stat B] '
'[units]) and [more/less] variability ([spread A] vs [spread B] [units]) tha'
'n [group B]. [Group A] is [shape A] while [group B] is [shape B], with [com'
'pare unusual features].'
),
('Interpret z-Score',
'An observation of [x] [units] for [variable] is [abs z] standard deviations'
' [above/below] the mean of [mean] [units] for [group/population].'
),
('Interpret Percentile',
'Approximately [p]% of [observational units] in [group/population] have a [v'
'ariable] less than or equal to [value] [units].'
),
('Justify Center & Spread',
'Because the distribution of [variable] is [skewed / has outliers], [median '
'/ IQR] is more appropriate because it is resistant to [skewness / outliers]'
'. (If approx symmetric with no outliers: use [mean / SD].)'
),
('Two-Way Association',
'There [is / is not] evidence of an association between [var 1] and [var 2] '
'because the conditional proportion of [category] [differs / is similar] acr'
'oss [var 1] groups ([p1] for [group 1] vs [p2] for [group 2]).'
),
('Explain Sampling Bias',
'This [sampling method] introduces [voluntary response / undercoverage / non'
'response / response] bias because [who is missed or why answers skew], caus'
'ing the sample [statistic] to systematically [overestimate / underestimate]'
' the true [parameter] for [population].'
),
('Scope of Generalization',
'Because [units] were [randomly selected from / not randomly selected from] '
'[population], results can be generalized to [all units in that population /'
' only individuals similar to those in the study].'
),
('Cause and Effect',
'Because treatments were [randomly assigned / not randomly assigned] to [exp'
'erimental units], a cause-and-effect conclusion between [explanatory] and ['
'response] [can / cannot] be made.'
),
('Explain Confounding',
'[Variable Z] is a confounding variable because it is associated with [expla'
'natory] ([explain link]) and also affects [response] ([explain effect]), ma'
'king it impossible to separate its effect from [explanatory].'
),
('Why Random Assignment',
'Randomly assigning [units] to [treatments] creates treatment groups roughly'
' equal in extraneous variables such as [variable], reducing confounding so '
'differences in [response] can be attributed to [treatments].'
),
('Why Blocking',
'Blocking by [blocking variable] groups [units] with similar [blocking varia'
'ble] values, separating variation in [response] caused by [blocking variabl'
'e] and allowing a more precise comparison of [treatments].'
),
('Interpret RV Mean',
'Over many repeated [trials / selections] of [process], the long-run average'
' [random variable in context] is approximately [mu] [units].'
),
('Interpret RV SD',
'Over many repeated [trials / selections] of [process], individual values of'
' [random variable in context] typically differ from the mean of [mu] [units'
'] by about [sigma] [units].'
),
('Interpret CI (1 Param)',
'We are [C]% confident that the interval from [a] to [b] [units] captures th'
'e true [proportion / mean / mean difference (order)] of [variable] for [pop'
'ulation].'
),
('Interpret CI (2 Param)',
'We are [C]% confident that the interval from [a] to [b] [units] captures th'
'e true difference ([group 1] minus [group 2]) in [proportion / mean] of [va'
'riable] between [pop 1] and [pop 2].'
),
('Interpret Conf Level',
'In repeated random sampling of size [n] from [population], approximately [C'
']% of the [C]% confidence intervals constructed using this method will capt'
'ure the true [parameter in context].'
),
('Claim from CI',
'Because [claimed value / 0] [is / is not] contained in the [C]% confidence '
'interval ([a], [b]), there [is not / is] convincing statistical evidence th'
'at [claim about parameter in context].'
),
('Interpret p-Value',
'Assuming [H0 in context is true], the probability of obtaining a [statistic'
' / test statistic] as extreme or more extreme than [observed value] purely '
'by chance is [p-value].'
),
('Test Decision & Concl',
'Because p-value = [val] [<= / >] alpha = [alpha], we [reject / fail to reje'
'ct] H0. There [is / is not] convincing statistical evidence that [Ha in con'
'text, naming parameter and population].'
),
('Type I Error',
'A Type I error occurs if we conclude [Ha in context] when [H0 in context] i'
's actually true. In context, this would mean [real-world consequence].'
),
('Type II Error',
'A Type II error occurs if we fail to find convincing evidence for [Ha in co'
'ntext] when [Ha in context] is actually true. In context, this would mean ['
'real-world consequence].'
),
('Interpret Power',
'If the true [parameter] is actually [specific alt value in context], there '
'is a [power] probability of correctly rejecting H0 and finding convincing e'
'vidence that [Ha in context].'
),
('Chi-Sq Homog Hypotheses',
'H0: There is no difference in the distribution of [categorical variable] ac'
'ross [populations / treatments]. Ha: There is a difference in the distribut'
'ion of [categorical variable] across [populations / treatments].'
),
('Chi-Sq Indep Hypotheses',
'H0: There is no association between [var 1] and [var 2] in [population] (th'
'ey are independent). Ha: There is an association between [var 1] and [var 2'
'] in [population] (they are not independent).'
),
('Describe Scatterplot',
'The scatterplot shows a [strong / moderate / weak], [positive / negative], '
'[linear / nonlinear] relationship between [explanatory x] and [response y],'
' with [clusters / outliers or no unusual features].'
),
('Interpret Slope',
'For each additional 1 [x-unit] increase in [explanatory x], the predicted ['
'response y] [increases / decreases] by [abs b] [y-units], on average.'
),
('Interpret y-Intercept',
'When [explanatory x] is 0 [x-units], the predicted [response y] is [a] [y-u'
'nits]. [Add if invalid: This has no meaningful interpretation because x = 0'
' is outside the data range / yields an impossible value.]'
),
('Interpret Residual',
'For [individual / x = val], the observed [response y] is [abs residual] [y-'
'units] [above / below] the predicted value, meaning the linear model [under'
'predicted / overpredicted] [response y].'
),
('Interpret r-Squared',
'Approximately [r^2*100]% of the variation in [response y] is explained by t'
'he linear relationship with [explanatory x].'
),
('Justify Linear Model',
'Because the residual plot shows [random scatter around 0 with no clear patt'
'ern / a clear curved pattern], a linear regression model [is / is not] appr'
'opriate for predicting [y] from [x].'
),
('SRS Sampling Steps',
'Assign each [unit] in [population] a unique integer from 1 to [N]. Use a ra'
'ndom number generator to pick [n] unique integers from 1 to [N], ignoring r'
'epeats. Include the [n] [units] matching those numbers in the sample.'
),
('Stratified Sample Steps',
'Divide [population] into homogeneous strata by [stratifying variable]. With'
'in each stratum, label [units] 1 to [N_k] and use an SRS (unique random int'
'egers, ignoring repeats) to select [n_k] [units]. Combine all selected [uni'
'ts].'
),
('Cluster Sample Steps',
'Divide [population] into heterogeneous clusters by [grouping variable]. Num'
'ber clusters 1 to [M] and use an SRS (unique random integers, ignoring repe'
'ats) to select [k] clusters. Sample every [unit] inside the [k] selected cl'
'usters.'
),
('CRD Assignment Steps',
'Label all [N] [units] 1 to [N]. Use a random number generator (ignoring rep'
'eats) to select [n1] integers for [treatment 1] and assign the remaining [n'
'2] [units] to [treatment 2]. Measure and compare [response] across treatmen'
't groups.'
),
('Block Design Steps',
'Group [units] into blocks by [blocking variable]. Within each block, label '
'[units] 1 to [b], randomly pick [b/k] unique integers (ignoring repeats) fo'
'r [treatment 1], and assign the rest to [other treatments]. Compare [respon'
'se].'
),
('Matched Pairs Steps',
'Pair [units] with similar [matching variable] (or give each [unit] both tre'
'atments). Within each pair, randomly assign one [unit] to [treatment 1] and'
' the other to [treatment 2] (or randomize order). Measure differences in [r'
'esponse].'
),
('Simulation Steps',
'Assign [digits/outcomes] to [event] (prob [p]) and [rest] to [not event]. D'
'raw [with/without] replacement until [stopping rule] for one trial and reco'
'rd [outcome/count]. Repeat many times; estimate prob as [successes / total '
'trials].'
),
('Chi-Sq Expected Counts',
'For cell ([row], [col]), expected count = ([row total] * [col total]) / [ta'
'ble total] = [val]. Under H0, we expect [val] [units] in [row] to fall in ['
'col]. Check condition: smallest expected count is [min val] > 5, so conditi'
'on holds.'
),
('Chi-Sq Conclusion',
'Because p-value = [val] [<= / >] alpha = [alpha], we [reject / fail to reje'
'ct] H0. There [is / is not] convincing evidence of [a difference in the dis'
't of (var) across (groups) / an association between (var 1) and (var 2) in '
'(pop)].'
),
('Interpret Std Error',
'In repeated random samples of size [n] from [population], the sample [propo'
'rtion / mean / diff] of [variable] typically varies from the true populatio'
'n [parameter in context] by about [SE] [units].'
),
('Interpret Margin Error',
'With [C]% confidence, the true [proportion / mean / diff] of [variable] for'
' [population] is within [MOE] [units] of the sample estimate [stat] [units]'
' (half the [C]% confidence interval width).'
),
('Describe Sampling Dist',
'The sampling dist of [p-hat / x-bar] has mean [mu or p] [units], SD [val] ['
'units] (valid since [n] <= 0.10*[N]), and approx normal shape because [np &'
' n(1-p) >= 10 / pop is normal / n >= 30 by CLT].'
),
('Randomization p-Value',
'In [M] simulated randomizations assuming no effect, [k] trials had a [stat]'
' [>= / <= / as extreme as] [obs val], giving est. p-value = [k]/[M] = [p]. '
'Because [p] is [small / large], [obs val] [is unlikely / could easily occur'
'] by chance.'
),
('Test Hypotheses (z/t)',
'H0: [p = p0 / mu = mu0 / p1 - p2 = 0 / mu1 - mu2 = 0]; Ha: [use <, >, or !='
']. Define [param] as the true [proportion / mean / mean diff (order)] of [v'
'ariable] for [population(s)] at alpha = [alpha].'
),
('Inference 4-Step Plan',
'Name: [1/2-sample z/t or chi-sq] [test/CI] for [param]. Plan: check [random'
' sample/assign], [n <= 0.10*N if sampling], and [large counts / n>=30 / no '
'skew/outliers / exp>5]. Do: [stat, df, p-val or (a,b)]. Conclude in context'
'.'
),
]
