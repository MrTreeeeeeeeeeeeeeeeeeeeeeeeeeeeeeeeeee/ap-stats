cards=[
('Range & IQR',
'Range=max-min; IQR=Q3-Q1. Q1=25th pct, Q3=75th pct. Use IQR as resistant sp'
'read for skewed data or boxplots; range is sensitive to outliers.'
),
('Outlier Fences (IQR)',
'Low outlier: x<Q1-1.5*IQR; High outlier: x>Q3+1.5*IQR. Q1,Q3=quartiles, IQR'
'=Q3-Q1. Use to flag outliers in 1-variable quantitative data and modified b'
'oxplots.'
),
('Sample Variance',
's^2=sum((x_i-xbar)^2)/(n-1), so s=sqrt(s^2). x_i=values, xbar=mean, n=size.'
' Use when given variance and needing SD, or computing spread in squared uni'
'ts.'
),
('Z-Score & Inverse',
'z=(x-mu)/sigma (sample: (x-xbar)/s); x=mu+z*sigma. z=SDs from mean. Use to '
'standardize values, compare across scales, or find Normal probs and values.'
),
('Empirical Rule',
'For Normal N(mu,sigma): ~68% within mu+/-1*sigma, ~95% within mu+/-2*sigma,'
' ~99.7% within mu+/-3*sigma. Use for quick Normal probability or interval e'
'stimates.'
),
('Percentile',
'pct=100*(count of values<=x)/n. For Normal model: pct=100*P(X<=x)=100*norma'
'lcdf(-1E99,x,mu,sigma). Use to describe relative standing at or below value'
' x.'
),
('Linear Transformations',
'If Y=a+b*X: mean(Y)=a+b*mean(X), med(Y)=a+b*med(X), SD(Y)=abs(b)*SD(X), IQR'
'(Y)=abs(b)*IQR(X), Var(Y)=b^2*Var(X). Adding a shifts center only; b scales'
' center and spread.'
),
('Valid Prob Model',
'0<=P(x_i)<=1 and sum(P(x_i))=1 for all discrete outcomes x_i. Total area un'
'der any continuous density curve equals 1; P(X=c)=0 so P(X<c)=P(X<=c) for c'
'ontinuous X.'
),
('Complement & At Least 1',
'P(A^c)=1-P(A). For n indep trials with prob p: P(at least 1)=1-P(none)=1-(1'
'-p)^n. Use when finding the opposite outcome is faster than summing cases.'
),
('Multiplication Rule',
'P(A and B)=P(A)*P(B given A)=P(B)*P(A given B). Use to find joint probabili'
'ty of two events, especially along branches of a tree diagram.'
),
('Independent Events',
'A and B are independent iff P(A given B)=P(A) iff P(A and B)=P(A)*P(B). Use'
' to check independence in two-way tables or multiply probs of independent e'
'vents.'
),
('Mutually Exclusive',
'Disjoint events have P(A and B)=0, so P(A or B)=P(A)+P(B). If P(A)>0 and P('
'B)>0, mutually exclusive events are never independent.'
),
('Total Prob & Bayes',
'P(B)=P(A)*P(B given A)+P(A^c)*P(B given A^c); P(A given B)=P(A)*P(B given A'
')/P(B). Use to reverse conditional probabilities from a tree diagram.'
),
('Combinations nCr',
'nCr(n,x)=n!/(x!*(n-x)!), with 0!=1. n=total items, x=chosen items. Use to c'
'ount ways to arrange x successes in n binomial trials.'
),
('Binomial Cumulative',
'P(X>=k)=1-P(X<=k-1); P(X>k)=1-P(X<=k); P(a<=X<=b)=P(X<=b)-P(X<=a-1). Use wi'
'th binomcdf(n,p,k) since binomial X takes integer values 0..n.'
),
('Continuous Uniform',
'On [a,b]: height=1/(b-a), P(c<=X<=d)=(d-c)/(b-a) for a<=c<=d<=b, mean=(a+b)'
'/2. Use for continuous RVs with constant density over an interval.'
),
('10% Condition',
'n<=0.10*N (or 10*n<=N). n=sample size, N=pop size. Check when sampling with'
'out replacement so observations are approx independent and SD/SE formulas a'
'pply.'
),
('Large Counts (Props)',
'n*p>=10 and n*(1-p)>=10 (use p_hat for CI, p0 for one test, pooled p for tw'
'o-prop equality test; check each group). Check sampling dist of p_hat (or B'
'inomial) is approx Normal.'
),
('Normal Cond (Means)',
'Population is Normal, OR n>=30 (CLT), OR sample plot shows no strong skew/o'
'utliers (check both groups for 2-mean). Also check design and independence.'
),
('ME & Est From CI',
'ME=(crit)*(SE). Given CI (L,U): point est=(L+U)/2 and ME=(U-L)/2. Use to re'
'cover statistic and margin of error from a printed interval.'
),
('Common z* Criticals',
'90% CI: z*=1.645; 95% CI: z*=1.960; 99% CI: z*=2.576. Any level C: z*=invNo'
'rm((1+C)/2,0,1). Use for 1-prop and 2-prop z-intervals and sample size.'
),
('Sample Size (1-Prop)',
'n>=p*(1-p)*((z*)/ME)^2; if p unknown use p=0.5 (max n). z*=crit value, ME=t'
'arget margin of error. Always round n UP to next whole number.'
),
('1-Prop Z-Test Stat',
'z=(p_hat-p0)/sqrt(p0*(1-p0)/n). p_hat=sample prop, p0=null prop, n=size. Us'
'e for 1-prop significance test (uses null p0 in SE, not p_hat).'
),
('2-Prop Z-Test Stat',
'z=(p_hat1-p_hat2)/sqrt(p_hat_c*(1-p_hat_c)*(1/n1+1/n2)), p_hat_c=(x1+x2)/(n'
'1+n2). x1,x2=success counts. Use to test H0: p1=p2 for two indep groups.'
),
('Errors & Power',
'alpha=P(Type I: reject true H0); beta=P(Type II: fail to reject false H0); '
'Power=1-beta=P(reject false H0). Increase Power via larger n, larger alpha,'
' or larger effect.'
),
('P-Value Decision Rule',
'If p-value<=alpha: reject H0 (convincing evidence for Ha). If p-value>alpha'
': fail to reject H0 (not convincing evidence for Ha). Never accept H0.'
),
('Chi-Square Expected',
'E=(row total)*(col total)/(grand total). Use in chi-square tests of homogen'
'eity or independence on two-way tables; Topic 3.14 asks for all E>5.'
),
('Chi-Square 2-Way df',
'df=(r-1)*(c-1). r=number of rows, c=number of columns in two-way table (exc'
'luding totals). Right-tailed p-value=chi2cdf(chi^2,1E99,df).'
),
('Sample Size (1-Mean)',
'Approx n>=((z*)*sigma/ME)^2. z*=crit value, sigma=known or estimated pop SD'
', ME=target margin of error. Always round n UP to next whole number.'
),
('1-Sample t-Procedure',
't=(xbar-mu0)/(s/sqrt(n)), CI=xbar+/-(t*)*(s/sqrt(n)), df=n-1. xbar=sample m'
'ean, mu0=null mean, s=sample SD, n=size. Use for 1 pop mean with sigma unkn'
'own.'
),
('Paired t-Procedure',
'd_i=x1_i-x2_i; t=(d_bar-mu_d0)/(s_d/sqrt(n)), CI=d_bar+/-(t*)*(s_d/sqrt(n))'
', df=n-1. d_bar,s_d=mean,SD of diffs. Use for matched pairs or before/after'
' data.'
),
('2-Sample t-Procedure',
't=((xbar1-xbar2)-0)/sqrt(s1^2/n1+s2^2/n2); CI=(xbar1-xbar2)+/-(t*)*SE. Cons'
'ervative df=min(n1-1,n2-1) or Welch tech df. Use for two independent group '
'means.'
),
('Correlation r',
'r=(1/(n-1))*sum(((x_i-xbar)/s_x)*((y_i-ybar)/s_y)). -1<=r<=1, unitless, sym'
'metric in x,y. Measures linear strength/direction only; not resistant to ou'
'tliers.'
),
('LSRL Slope b',
'b=r*(s_y/s_x). r=correlation, s_y=SD of y, s_x=SD of x. Predicted change in'
' y per 1-unit increase in x; units are (y-units)/(x-units).'
),
('LSRL Intercept a',
'a=ybar-b*xbar. xbar,ybar=means of x and y, b=slope. Predicted y when x=0; L'
'SRL always passes through the point (xbar,ybar).'
),
('Residual',
'e=y-y_hat (actual minus predicted). e>0 means point is above line (underpre'
'dicted). For LSRL, sum(e)=0 and mean(e)=0; plot e vs x to check linearity.'
),
('Residual Std Dev (s)',
's=sqrt(sum((y_i-y_hat_i)^2)/(n-2)). y_i=actual, y_hat_i=predicted, n=pairs,'
' df=n-2. Measures typical prediction error (residual size) in units of y.'
),
('Coeff of Det (R^2)',
'R^2=r^2=1-SSE/SST, SSE=sum((y-y_hat)^2), SST=sum((y-ybar)^2); r=sign(b)*sqr'
't(R^2). Fraction of variation in y explained by LSRL on x (use R-Sq, not R-'
'Sq adj).'
),
]
