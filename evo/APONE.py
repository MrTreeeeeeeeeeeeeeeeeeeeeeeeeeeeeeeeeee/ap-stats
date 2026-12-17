cards=[
('Study Basics',
'A statistical study collects data from a sample (size n) to answer an inves'
'tigative question about a larger population (size N) when measuring every u'
'nit is too large or difficult. Always tie numbers and conclusions back to t'
'he real-world units, variable, and population ("in context").'
),
('Investigative Questions',
'A valid investigative question has a defined purpose, stays fixed before da'
'ta analysis, and can be answered with collectible data. Include three parts'
': the variable(s) of interest, the analysis goal (parameter and direction f'
'or a test, or range estimation for a CI), and the population (plus causatio'
'n if randomized experiment).'
),
('Variables & Summaries',
'An observational unit is each item or individual measured. A variable chang'
'es across units: categorical uses group labels; quantitative uses counted ('
'discrete) or measured (continuous) numbers with units. Parameters summarize'
' populations; statistics summarize samples and estimate unknown parameters.'
),
('One-Cat Tables & Graphs',
'Frequency tables list counts; relative frequency tables list proportions (s'
'ame info as percents or ratios). Bar charts match bar length to counts or p'
'roportions; pie chart slices show proportions summing to 100%. Use relative'
' frequencies when comparing groups of different sizes.'
),
('One-Quant Graphs',
'Histograms group quantitative values into ordered bins, where changing bin '
'width alters the visual shape. Stem-and-leaf plots split values into ordere'
'd stems and leaves, preserving exact digits. Dotplots stack one dot per val'
'ue over a number line. All three preserve numeric order and show gaps and c'
'lusters.'
),
('Shape & Dist Features',
'Describe one quantitative variable by shape, center, variability, and unusu'
'al features in context. Right-skewed means a longer right tail toward large'
'r values; left-skewed means a longer left tail; symmetric mirrors across th'
'e center. Note peaks (unimodal, bimodal, roughly uniform), outliers, gaps, '
'and clusters.'
),
('Center & Variability',
'Mean and median measure center. Range (max - min), IQR (Q3 - Q1, width of t'
'he middle 50%), and standard deviation (typical distance from the mean) mea'
'sure variability. The pth percentile has p% of ordered values at or below i'
't; Q1 is the 25th percentile and Q3 is the 75th.'
),
('Resistant Measures',
'Median and IQR are resistant because extreme outliers or skewness barely ch'
'ange them. Mean, range, and standard deviation are nonresistant and get pul'
'led toward outliers or long tails. Choose median and IQR for skewed distrib'
'utions or data with outliers; choose mean and SD for roughly symmetric data'
' without outliers.'
),
('Outliers & Unit Changes',
'Two standard outlier checks: values below Q1 - 1.5*IQR or above Q3 + 1.5*IQ'
'R, or values more than 2 SD from the mean. Changing units alters summary st'
'atistics: adding a constant shifts center and quartiles while leaving sprea'
'd unchanged; multiplying by b scales the mean by b and spread by abs(b).'
),
('Boxplots & Mean-Median',
'A boxplot graphs the five-number summary (min, Q1, median, Q3, max), with t'
'he box spanning the middle 50% and whiskers reaching the extreme non-outlie'
'rs while outliers appear as separate marks. Typically mean > median when ri'
'ght-skewed, mean < median when left-skewed, and mean ~ median when symmetri'
'c.'
),
('Comparing Distributions',
'Compare quantitative groups using explicit comparison language (greater, sm'
'aller, wider) for center, variability, shape, and unusual features in conte'
'xt. Histograms, dotplots, and stemplots show clusters, gaps, and modes; box'
'plots hide those features. Use z-scores to compare relative position within'
' or across distributions.'
),
('Study Types & Census',
'A census collects data from every member of a population. An observational '
'study records variables without imposing treatments, including surveys, pro'
'spective studies (tracking forward), and retrospective studies (looking bac'
'k at past data). An experiment actively assigns treatments to experimental '
'units.'
),
('Scope of Conclusions',
'Random selection from a population supports generalizing findings to that e'
'ntire population. Volunteer samples may be biased. Avoid population-wide cl'
'aims. Only random assignment of treatments in an experiment supports a caus'
'e-and-effect conclusion.'
),
('Confounding Variables',
'A confounding variable is associated with both the explanatory variable and'
' the response variable, creating an alternate explanation for the observed '
'link. Confounding prevents causal conclusions in observational studies. Ran'
'dom assignment in a well-designed experiment reduces confounding by balanci'
'ng variables across groups.'
),
('Random Sampling Methods',
'Sampling without replacement selects each unit at most once; with replaceme'
'nt allows repeats. In a simple random sample (SRS), every sample of size n '
'has an equal chance of selection via a random mechanism. A systematic sampl'
'e chooses a random starting point and selects every kth unit thereafter.'
),
('Stratified vs Cluster',
'Stratified random sampling divides a population into homogeneous strata and'
' takes an SRS within each stratum, ensuring representation and often reduci'
'ng variability. Cluster random sampling divides into heterogeneous mini-pop'
'ulations (clusters), randomly selects clusters, and samples every unit insi'
'de chosen clusters.'
),
('Sampling Bias Types',
'Sampling bias systematically pushes a statistic above or below the true par'
'ameter. Voluntary response relies on self-selected volunteers. Undercoverag'
'e leaves out or underrepresents part of the population. Nonresponse occurs '
'when selected units do not reply. Response bias comes from leading wording '
'or inaccurate self-reports.'
),
('Experiment Elements',
'Experiments impose factor levels (treatments) on experimental units (subjec'
'ts when people) and measure a response. Four core elements: comparison of t'
'wo or more treatments (often a control group), random assignment, replicati'
'on (more than one unit per treatment), and direct control of extraneous var'
'iables.'
),
('Blinding & Placebo',
'A placebo is an inactive treatment given to a control group; the placebo ef'
'fect is a response to the expectation of treatment. Single-blind (single-ma'
'sked) hides treatment identity from participants or evaluators; double-blin'
'd hides it from both to prevent biased responses or assessments.'
),
('Experimental Designs',
'Completely randomized design (CRD) assigns units to treatments purely at ra'
'ndom. Randomized block design groups homogeneous units by a blocking variab'
'le, then randomly assigns all treatments within each block for more precise'
' comparisons. Matched pairs is a 2-treatment block design using matched pai'
'rs or random order on one unit.'
),
('Convenience sampling',
'A convenience sample takes whoever is easy to reach. Identify who is left o'
'ut and why their responses might differ. A larger sample from the same bias'
'ed source can still miss the target.'
),
]
