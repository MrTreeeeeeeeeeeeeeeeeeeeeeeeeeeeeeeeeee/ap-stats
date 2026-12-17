cards=[
('Sample Mean',
'xbar=(1/n)*sum(x_i)=sum(x_i)/n. x_i=data values, n=sample size, xbar=sample'
' mean. Use as center measure for roughly symmetric quantitative data withou'
't strong outliers.'
),
('Sample Std Dev',
's=sqrt((1/(n-1))*sum((x_i-xbar)^2))=sqrt(sum((x_i-xbar)^2)/(n-1)). x_i=valu'
'es, xbar=mean, n=size, s=sample SD. Use for typical distance from mean in s'
'ymmetric data.'
),
('LSRL Predicted Value',
'y_hat=a+b*x. y_hat=predicted response, a=y-intercept, b=slope, x=explanator'
'y value. Use to predict y from x using a fitted linear regression line (avo'
'id extrapolation).'
),
('General Addition Rule',
'P(A or B)=P(A)+P(B)-P(A and B). P(A), P(B)=event probs, P(A and B)=both occ'
'ur. Use for union probability of any two events without double-counting ove'
'rlap.'
),
('Conditional Prob',
'P(A given B)=P(A and B)/P(B). P(A and B)=joint prob, P(B)=prob of given eve'
'nt (>0). Use to find prob of A restricted to outcomes where B occurs.'
),
('Discrete RV Mean & SD',
'mu_X=E(X)=sum(x_i*P(x_i)); sigma_X=sqrt(sum((x_i-mu_X)^2*P(x_i))). x_i=valu'
'e, P(x_i)=prob, mu_X=mean, sigma_X=SD. Use for expected value and spread of'
' discrete RV X.'
),
('Binomial Probability',
'P(X=x)=nCr(n,x)*p^x*(1-p)^(n-x), x=0,1,...,n. n=fixed trials, x=successes, '
'p=success prob. Use for exact count of successes in independent binary tria'
'ls with fixed p.'
),
('Binomial Mean & SD',
'mu_X=n*p; sigma_X=sqrt(n*p*(1-p)). n=trials, p=success prob, mu_X=mean, sig'
'ma_X=SD. Use for center and spread of binomial count X (or Normal approx if'
' n*p,n*(1-p)>=10).'
),
('Test Statistic',
'test stat=(statistic-parameter)/(SE of statistic). statistic=sample est, pa'
'rameter=null value, SE=std error. Use in significance tests to convert esti'
'mate to z or t.'
),
('Confidence Interval',
'CI=statistic+/-(crit value)*(SE of statistic). statistic=point est, crit=z*'
' or t*, SE=std error. Use to estimate an unknown population parameter at a '
'chosen confidence level.'
),
('Chi-Square Statistic',
'chi^2=sum((Observed-Expected)^2/Expected). Observed=table count, Expected=c'
'ount under H0. Use for chi-square tests of homogeneity or independence on t'
'wo-way tables.'
),
('1-Prop Mean & SD',
'mu_(p_hat)=p; sigma_(p_hat)=sqrt(p*(1-p)/n). p=pop prop, p_hat=sample prop,'
' n=size. Use for sampling dist of p_hat (10% cond) and SE in 1-prop z-test '
'with null p0.'
),
('1-Prop Std Error',
'SE_(p_hat)=sqrt(p_hat*(1-p_hat)/n). p_hat=sample prop, n=sample size. Use f'
'or 1-prop z-interval when true pop prop p is unknown and 10% condition hold'
's.'
),
('2-Prop Mean & SD',
'mu_(p_hat1-p_hat2)=p1-p2; sigma=sqrt(p1*(1-p1)/n1+p2*(1-p2)/n2). p1,p2=pop '
'props, n1,n2=sizes. Use for sampling dist of difference between two indepen'
'dent sample props.'
),
('2-Prop Unpooled SE',
'SE_(p_hat1-p_hat2)=sqrt(p_hat1*(1-p_hat1)/n1+p_hat2*(1-p_hat2)/n2). p_hat1,'
'p_hat2=sample props, n1,n2=sizes. Use for 2-prop z-interval when p1=p2 is n'
'ot assumed.'
),
('2-Prop Pooled SE',
'SE=sqrt(p_hat_c*(1-p_hat_c))*sqrt(1/n1+1/n2), p_hat_c=(n1*p_hat1+n2*p_hat2)'
'/(n1+n2). n1,n2=sizes, p_hat1,p_hat2=sample props, p_hat_c=pooled prop. Use'
' in 2-prop z-test when H0 assumes p1=p2.'
),
('1-Mean Mean & SD',
'mu_xbar=mu; sigma_xbar=sigma/sqrt(n). mu=pop mean, sigma=pop SD, n=sample s'
'ize. Use for sampling dist of xbar when population sigma is known and 10% c'
'ondition holds.'
),
('1-Mean Std Error',
'SE_xbar=s/sqrt(n). s=sample SD, n=sample size. Use for 1-sample t-interval '
'and 1-sample t-test for a mean (or paired mean) when population sigma is un'
'known.'
),
('2-Mean Mean & SD',
'mu_(xbar1-xbar2)=mu1-mu2; sigma=sqrt(sigma1^2/n1+sigma2^2/n2). mu1,mu2=pop '
'means, sigma1,sigma2=pop SDs, n1,n2=sizes. Use for sampling dist of diff of'
' two indep means.'
),
('2-Mean Std Error',
'SE_(xbar1-xbar2)=sqrt(s1^2/n1+s2^2/n2). s1,s2=sample SDs, n1,n2=sizes. Use '
'for 2-sample t-interval and 2-sample t-test comparing two independent group'
' means.'
),
]
