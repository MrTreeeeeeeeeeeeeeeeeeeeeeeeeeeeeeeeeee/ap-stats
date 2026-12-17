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
for greek in (True,False):
 APUI.greek=greek
 for i in range(8):
  for title,s in APRUN.library(i):
   assert len(APUI.notation(title))<=23,(greek,title)
   text=APUI.notation(s).lower()
   assert not any(bad in text for bad in ('mean mean','sd sd','level level')),(title,text)
APUI.greek=True
codes={t[2] for group in APTOOLS.tools for t in group}
assert codes==set(cases),codes.symmetric_difference(cases)
def menu(keys):
 with patch('builtins.input',side_effect=keys),redirect_stdout(io.StringIO()) as buf:APRUN.start()
 return buf.getvalue()
assert 'sample s' in menu(['','','','1,2,3','a','a','a','a'])
assert 'One-variable' in menu(['h','a','a'])
with patch('builtins.input',side_effect=['abc','-1','1.1','.25']),redirect_stdout(io.StringIO()):assert APUI.ask('p','p')==.25
with patch.object(APUI,'wait_key',side_effect=[34,21,24,24]),patch.object(APUI,'disp_clr',create=True),patch('builtins.input',return_value='1'),redirect_stdout(io.StringIO()) as buf:APRUN.start()
assert 'random variables' in ' '.join(buf.getvalue().split())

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
close(val('R1','b=r*sy/sx'),1.2,1e-6)
close(val('X3','Power at true p'),0.5163234,1e-5)
close(val('P0','Probability'),stats.norm.cdf(12,10,2)-stats.norm.cdf(8,10,2),1e-6)
assert 'STOP' not in execute('S0','100 .9 0')
assert 'Small counts' not in execute('X3','.9 .8 100 .05 0')
p3_out=execute('P3','.7 .2 4 .9')
assert 'Both = 0\n' in p3_out and '= -' not in p3_out
assert 'n choose k = 155117520\n' in execute('P9','30 15')
p6_inv=execute('P6','9 4 .975')
assert 't* = 2.262157' in p6_inv and 'cutoff*SD' not in p6_inv
p6_tail=execute('P6','9 1 2.262157')
assert 't = 2.262157' in p6_tail and '(x-mu)/SD' not in p6_tail
try:
 execute('D1','1,2 100000,-99999')
 raise AssertionError('Negative frequency accepted')
except ValueError:pass
print(len(codes),'solver routes,',checks,'numeric comparisons passed; controls, validation and cards passed')


# Check optional TI calls both when callable and when present but failing.
from types import SimpleNamespace
import builtins
def unavailable(*args):
 raise RuntimeError('API unavailable')
with patch.object(APUI,'wait_key',side_effect=[25,34,24,26,105,21]):
 assert [APUI.key() for i in range(6)]==list('wsaddh')
frames=[]
with patch.object(APUI,'screen',side_effect=lambda rows,*args:frames.append(rows)),patch.object(APUI,'wait_key',side_effect=[34,21,24,26,24,24]):
 APRUN.start()
assert all(len(f)<=7 and all(len(row)<=24 for row in f) for f in frames)
assert frames[1][2].startswith('>Prob') and frames[2][0].startswith('Prob')
for recall,values in [(lambda i:[i,i+1],['L1']),(unavailable,['L1','','1,2'])]:
 with patch.dict(sys.modules,{'ti_system':SimpleNamespace(recall_list=recall)}),patch('builtins.input',side_effect=values),redirect_stdout(io.StringIO()):
  assert APUI.vec('Test')==[1,2]
assert APRUN.diagnostic().startswith('PASS')
print('TI key mapping, list access and fallback, self-check passed')
from unittest.mock import Mock
native=Mock()
with patch.object(APUI,'disp_at',native),patch.object(APUI,'disp_clr',create=True) as clear:
 APUI.previous=None
 APUI.screen(frames[0])
 assert frames[0][0]=="AP STATS 26-27 1/2" and len(frames[0])==7
 assert frames[0][-1]=="< Back  > Open  2nd Help"
 assert native.call_count==9 and clear.call_count==1
 assert native.call_args_list[2].args==(3,' Data & study design'.ljust(31),'left',7,4)
 native.reset_mock()
 APUI.screen(frames[1])
 assert native.call_args_list[0].args[1]==" Data & study design"
 assert [c.args[0] for c in native.call_args_list]==[3,4]
 assert native.call_args_list[1].args[-2:]==(7,4)
 native.reset_mock()
 APUI.screen(frames[1])
 assert not native.called
 APUI.screen(['Short','Page'])
 assert all(c.args[1].strip()=='' for c in native.call_args_list if c.args[0]>2)
 assert clear.call_count==1
 APUI.previous=None
print('Native menu: 2 updated rows per move, 0 for repeat, stale rows erased')
def enter(seq,fn):
 frames=[]
 with patch.object(APUI,'screen',side_effect=lambda rows,*args:frames.append(rows)),patch.object(APUI,'wait_key',side_effect=seq):
  value=fn()
 assert all(len(f)<=7 and all(len(t)<=24 for t in f) for f in frames)
 return value,frames
value,f=enter([104,93,103,83,23,82,105],lambda:APUI.ask("Mean"))
assert value==-2.4
value,f=enter([73,62,92,103,83,105],lambda:APUI.vec("Data"))
assert value==[8,1.5]
value,f=enter([74,83,105,45,103,74,83,26],lambda:APUI.ask("Confidence","a"))
assert value==.95 and any('Use 0 < value < 1' in row for row in f)
value,f=enter([92,102,92,105,24,23,102,105,83,83,105,103,83,105,34,105,103,102,83,105],lambda:APUI.solve(APRUN.run,'I1','1 prop z test'))
assert '0.1586553' in value and f[5][3]=='> 101_'
value,f=enter([21,24,92,105],lambda:APUI.ask("n","n"))
assert value==1
with patch.dict(sys.modules,{'ti_system':SimpleNamespace(recall_list=lambda i:[i,7])}):
 value,f=enter([34,34,105,105],lambda:APUI.vec('Data'))
 assert value==[2,7]
print('Numeric entry, list picker, validation, help and backtracking passed')
for direction,keys,expected in [(0,[92,94,102],'z (standard score) = 2'),(1,[93],'x (raw score) = 130')]:
 value,frames=enter([92,102,102,105,92,83,105]+[34]*direction+[105]+keys+[105],lambda:APUI.solve(APRUN.run,'P10','Z-score'))
 assert expected in value
 assert 'x = raw score' in frames[7] and 'z = standard score' in frames[7]
assert set(APRUN.equations)==set(cases)
for greek in (True,False):
 APUI.greek=greek
 assert max(len(APUI.notation(v)) for v in APRUN.equations.values())<=24,greek
APUI.greek=True
# Verify multi-page show() header pagination and clean page-1 footer.
_,pf=enter([34,24],lambda:APUI.show('Long title','\n'.join('Line '+str(i) for i in range(8))))
assert pf[0][0].endswith('1/2') and 'Up prev' not in pf[0][-1] and pf[1][0].endswith('2/2') and 'Up prev' in pf[1][-1]
# Verify check() validation failure keeps earlier inputs intact in solve().
val_rec,rf=enter([92,102,105,83,105,92,102,105,93,102,105,105,45,84,105,34,34,105,103,102,83,105],lambda:APUI.solve(APRUN.run,'I3','2 prop z test'))
assert 'pHat1=5/10' in val_rec and 'pHat2=6/10' in val_rec and any('Check inputs' in r for fr in rf for r in fr)
native=Mock()
with patch.object(APUI,'disp_at',native),patch.object(APUI,'disp_clr',create=True) as clear,patch.object(APUI,'wait_key',side_effect=[92,93,105]):
 assert APUI.ask('Mean')==12
 assert [c.args[0] for c in native.call_args_list]==[1,2,3,4,5,6,7,4,4]
 assert clear.call_count==1
print('Native input: 1 updated row per digit')
assert APUI.greek
assert APUI.notation('must multiply mu1-mu2 by sigma')=='must multiply \u03bc1-\u03bc2 by \u03c3'
for greek,seq in [(True,[25,24]),(False,[25,105]),(True,[34,105])]:
 _,frames=enter(seq,APUI.symbol_menu)
 assert APUI.greek==greek
 assert frames[0][-2 if seq[0]==25 else -3].startswith('>')
 value,frames=enter([92,102,102,105,92,83,105,105,92,94,102,105],lambda:APUI.solve(APRUN.run,'P10','Z-score'))
 assert frames[0][1]==('z=(x-\u03bc)/\u03c3' if greek else 'z=(x-mean)/SD')
 if not greek:assert frames[0][2]=='Mean' and frames[4][2]=='Standard deviation'
assert APUI.greek
print('Plain and Greek notation passed')
