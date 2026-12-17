cards=[
('Two-Way Tables & Graphs',
'A two-way (contingency) table displays counts or proportions for two catego'
'rical variables. Side-by-side bar charts, segmented bar charts, and mosaic '
'plots show one variable across categories of the other. Noticeable differen'
'ces in conditional bars across groups give evidence that the two variables '
'are associated.'
),
('Two-Way Rel Frequencies',
'In a two-way table, a joint relative frequency divides a cell count by the '
'table total. A marginal relative frequency divides a row or column total by'
' the table total. A conditional relative frequency restricts to one row or '
'column (cell / row total or cell / col total) and is used to compare groups'
' for association.'
),
('Simulations & LLN',
'A simulation maps random digits or chance outcomes to match real-world prob'
'abilities, runs many trials, and records counts to estimate true probabilit'
'y. Probability is long-run relative frequency. The Law of Large Numbers sta'
'tes that over many independent trials, empirical relative frequency settles'
' near the true probability.'
),
('Probability Basics',
'The sample space is the set of all nonoverlapping outcomes and has total pr'
'obability 1. Every event E satisfies 0 <= P(E) <= 1. For equally likely out'
'comes, P(E) = count of outcomes in E divided by total outcomes. The complem'
'ent rule P(not E) = 1 - P(E) simplifies "at least one" calculations.'
),
('Mutually Exclusive',
'Joint probability P(A and B) is the chance both events occur together. Mutu'
'ally exclusive (disjoint) events cannot happen at the same time, so P(A and'
' B) = 0. Two events with positive probabilities cannot be both mutually exc'
"lusive and independent, because one occurring forces the other's probabilit"
'y to 0.'
),
('Conditional Probability',
'Conditional probability P(A given B) = P(A and B) / P(B) gives the probabil'
'ity of A after restricting the sample space to B. Rearranging gives the gen'
'eral multiplication rule: P(A and B) = P(A)*P(B given A), which holds wheth'
'er A and B are independent or dependent.'
),
('Independence & Unions',
'Events A and B are independent if and only if knowing A occurred does not c'
'hange P(B), so P(A given B) = P(A) and P(B given A) = P(B). For unions ("A '
'or B or both"), P(A or B) = P(A) + P(B) - P(A and B); subtracting the inter'
'section avoids double-counting outcomes in both events.'
),
('Discrete Random Vars',
'A random variable assigns a numerical value to each outcome of a random pro'
'cess. A discrete random variable takes countable values; its probability di'
"stribution (table, graph, or function) gives each value's probability and s"
'ums to 1. A cumulative distribution gives P(X <= x) for each value.'
),
('RV Mean & SD Meaning',
'Parameters of a random variable are fixed values. Expected value E(X) or mu'
' is the long-run average outcome across many trials and need not equal a po'
'ssible single outcome. Standard deviation sigma is the typical deviation of'
' outcomes from the mean in the long run; variance is sigma^2.'
),
('Binomial Conditions',
'A random variable X is binomial if it counts successes in a fixed number n '
'of independent trials, each trial has only two outcomes (success or failure'
'), and the probability of success p stays constant across trials (failure i'
's 1 - p). Verify all four conditions in context before applying binomial ru'
'les.'
),
('Normal Distribution',
'A normal curve models continuous random variables as unimodal, bell-shaped,'
' and symmetric with total area 1. Mean mu sets center and SD sigma sets spr'
'ead: smaller sigma makes a taller, tighter peak; larger sigma makes a short'
'er, wider curve. The standard normal distribution has mu = 0 and sigma = 1.'
),
('Empirical Rule & Areas',
'In a normal distribution, roughly 68%, 95%, and 99.7% of values fall within'
' 1, 2, and 3 SD of the mean. Area under the curve gives interval probabilit'
'y. For the most extreme p% on both sides, place p/2% in each tail. Percenti'
'les and proportions compare relative positions within or between normal cur'
'ves.'
),
('Sampling & Randomize',
'A sampling distribution shows values of a statistic across all samples of s'
'ize n, often approximated by simulating random samples under an assumed par'
'ameter. A randomization distribution repeatedly reassigns responses to trea'
'tments to model chance variation. By CLT, the sampling distribution of x-ba'
'r becomes roughly normal as n grows.'
),
('Reading mosaic plots',
'For a mosaic with group on the horizontal axis, group width gives its share'
' of all cases. Segment height shows the response proportion within that gro'
'up. Rectangle area gives the joint proportion.'
),
]
