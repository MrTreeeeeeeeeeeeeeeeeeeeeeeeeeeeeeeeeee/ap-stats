"""Cross-check the actual emulated distribution functions against SciPy."""
from arm_replay import run,root
from scipy import stats
from math import isclose
program="""from APMATH import *
import gc
def emit(v):
 print('NUM','{:.14g}'.format(v))
for df in [0,1,2,5.5,9,30,500,1234]:
 for z in [-10,-3.1,-1,0,.2,1,2,5,8,13]:emit(sf(z,df))
 for p in [.0001,.01,.025,.1,.5,.9,.975,.99,.999]:emit(inv(p,df))
 gc.collect()
for df in [1,2,4,9,25,70]:
 for x in [0,.5,1,5,15,45,90,120]:emit(chi(x,df))
for n in [1,5,10,100,1000]:
 for p in [0,.001,.1,.3,.5,.95,1]:
  for k in sorted(set([0,1,n//2,int(n*p),n-1,n])):
   for value in binom(n,p,k):emit(value)
print('DONE')
"""
expected=[]
for df in [0,1,2,5.5,9,30,500,1234]:
 d=stats.t(df) if df else stats.norm
 expected.extend(d.sf([-10,-3.1,-1,0,.2,1,2,5,8,13]))
 expected.extend(d.ppf([.0001,.01,.025,.1,.5,.9,.975,.99,.999]))
for df in [1,2,4,9,25,70]:
 expected.extend(stats.chi2.sf([0,.5,1,5,15,45,90,120],df))
for n in [1,5,10,100,1000]:
 for p in [0,.001,.1,.3,.5,.95,1]:
  for k in sorted(set([0,1,n//2,int(n*p),n-1,n])):
   expected.extend([stats.binom.pmf(k,n,p),stats.binom.cdf(k,n,p),stats.binom.sf(k-1,n,p)])
log=run(program)
assert 'DONE' in log,log[-500:]
actual=[float(line[4:]) for line in log.splitlines() if line.startswith('NUM ')]
assert len(actual)==len(expected)
for i,(a,b) in enumerate(zip(actual,expected)):
 assert isclose(a,b,abs_tol=1e-11,rel_tol=2e-8),(i,a,b)
print(len(actual),'ARM numeric comparisons passed. Largest absolute difference',max(abs(a-b) for a,b in zip(actual,expected)))
