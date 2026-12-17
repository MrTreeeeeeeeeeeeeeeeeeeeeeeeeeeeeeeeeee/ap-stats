import sys,io,math,re,random
from unittest.mock import patch
from contextlib import redirect_stdout
sys.path.insert(0,'evo')
from scipy import stats
from APMATH import *
import APUI,APRUN,APTOOLS
from cases import cases,execute
checks=0
def close(a,b,tol=2e-8):
 global checks
 assert math.isclose(a,b,rel_tol=tol,abs_tol=1e-11),(a,b)
 checks+=1
for df in [0,1,2,5.5,9,30,500,1234]:
 dist=stats.t(df) if df else stats.norm
 for z in [-10,-3.1,-1,0,.2,1,2,5,8,13]:close(sf(z,df),dist.sf(z))
 for p in [.0001,.01,.025,.1,.5,.9,.975,.99,.999]:close(inv(p,df),dist.ppf(p))
for df in [1,2,4,9,25,70]:
 for x in [0,.5,1,5,15,45,90,120]:close(chi(x,df),stats.chi2.sf(x,df))
for n in [1,5,10,100,1000]:
 for p in [0,.001,.1,.3,.5,.95,1]:
  for k in {0,1,n//2,int(n*p),n-1,n}:
   for a,b in zip(binom(n,p,k),(stats.binom.pmf(k,n,p),stats.binom.cdf(k,n,p),stats.binom.sf(k-1,n,p))):close(a,b)
for i in range(8):
 for title,s in APRUN.library(i):
  assert all(len(x)<=24 for x in APUI.wrap(s))
codes={t[2] for group in APTOOLS.tools for t in group}
assert codes==set(cases),codes.symmetric_difference(cases)
def menu(keys):
 with patch('builtins.input',side_effect=keys),redirect_stdout(io.StringIO()) as buf:APRUN.start()
 return buf.getvalue()
assert 'sample s' in menu(['','','','1,2,3','0','0','0','0'])
assert 'One-variable' in menu(['4','0','0'])
assert 'Invalid' not in menu(['','0','0'])
with patch('builtins.input',side_effect=['abc','-1','1.1','.25']),redirect_stdout(io.StringIO()):assert APUI.ask('p','p')==.25
with patch.object(APUI,'wait_key',side_effect=[1,2,3,4,5,2,5,4,4]),patch.object(APUI,'disp_clr',create=True),patch('builtins.input',return_value='1'),redirect_stdout(io.StringIO()) as buf:APRUN.start()
assert 'random variables' in ' '.join(buf.getvalue().split())
APUI.keys.clear()
out={c:execute(c,v) for c,v in cases.items()}
def val(c,label):
 return float((chr(10)+out[c]).split(chr(10)+label+' = ')[1].splitlines()[0])
for c,v in [('I1',stats.norm.sf(1)),('I3',2*stats.norm.sf(abs((.55-.625)/sqrt((130/220)*(90/220)*(.01+1/120))))),('I5',stats.ttest_1samp_from_stats(12,3,20,10).pvalue if hasattr(stats,'ttest_1samp_from_stats') else stats.t.sf(2*sqrt(20)/3,19)*2),('I7',stats.ttest_1samp([1,2,3,4],0,alternative='greater').pvalue),('I9',stats.ttest_ind_from_stats(15,3,22,14,4,40,equal_var=False,alternative='less').pvalue),('C1',stats.chi2_contingency([[20,30],[40,10]],correction=False).pvalue)]:
 close(val(c,'p-value'),v,1e-6)
for c,mean,se,df in [('I0',.55,sqrt(.55*.45/100),0),('I2',-.075,sqrt(.55*.45/100+.625*.375/120),0),('I4',12,3/sqrt(20),19),('I6',1,stats.sem([-1,1,2,2]),3),('I8',1,sqrt(9/22+16/40),stats.ttest_ind_from_stats(15,3,22,14,4,40,equal_var=False).statistic*0+welch(3,22,4,40)[1])]:
 close(val(c,'estimate'),mean)
 close(val(c,'ME=critical*SE'),se*(stats.t.ppf(.975,df) if df else stats.norm.ppf(.975)),1e-6)
assert 'unreliable' in execute('I0','20 1 .95')
assert 'Do not rely' in execute('C1','2 5,5 5,5 1 .05')
assert 'Outliers 70' in out['D0']
assert '385' in out['N1']
close(val('P1','P(k<=X<=h)'),stats.binom.cdf(5,10,.3)-stats.binom.cdf(2,10,.3),1e-6)
close(val('R0','r'),stats.linregress([1,2,3,4],[1,3,9,12]).rvalue,1e-6)
print(len(codes),'solver routes,',checks,'numeric comparisons passed; controls, validation and cards passed')


# Check optional TI calls both when callable and when present but failing.
from types import SimpleNamespace
import builtins
def unavailable(*args):
 raise RuntimeError('API unavailable')
with patch.object(APUI,'wait_key',side_effect=unavailable),patch.object(APUI,'disp_clr',side_effect=unavailable,create=True),patch('builtins.input',side_effect=['1','0']),redirect_stdout(io.StringIO()):
 APUI.setup()
 assert not APUI.keys
 APUI.keys.extend([1,2,3,4,5])
 assert APUI.key()=='0' and not APUI.keys
for recall,values in [(lambda i:[i,i+1],['L1']),(unavailable,['L1','','1,2'])]:
 with patch.dict(sys.modules,{'ti_system':SimpleNamespace(recall_list=recall)}),patch('builtins.input',side_effect=values),redirect_stdout(io.StringIO()):
  assert APUI.vec('Test')==[1,2]
assert APRUN.diagnostic().startswith('PASS')
print('TI key failure recovery, list access and fallback, self-check passed')
