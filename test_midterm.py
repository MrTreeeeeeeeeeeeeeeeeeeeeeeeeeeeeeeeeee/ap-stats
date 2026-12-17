"""Exercise midterm routes using the same solver inputs as the full course."""
import io,contextlib
from unittest.mock import patch
from navigation import select,sequences,APTOOLS,APUI
startup=io.StringIO()
with patch('builtins.input',side_effect=['a']),contextlib.redirect_stdout(startup):
 exec('from MIDTERM import *',{})
assert 'AP STATS MIDTERM' in startup.getvalue() and '1A Data & graphs' in startup.getvalue()
import MIDTERM as m
routes=[]
full=[t for group in APTOOLS.tools for t in group]
inputs={}
for (_,_,code),path in zip(full,sequences[-len(full):]):
 # Skip the three menu selections (unit, solve, tool).
 for _ in range(3):path=path[path.index('')+1:]
 inputs[code]=path
def visit(path,expected):
 buf=io.StringIO()
 with patch('builtins.input',side_effect=path),contextlib.redirect_stdout(buf):
  m.start()
 out=buf.getvalue()
 assert expected in out and not any(x in out for x in ['Check inputs','Missing module','Restart and open']),out[-400:]
 routes.append(path)
for g in range(8):
 for i,(title,body) in enumerate(m.cards(g)):
  visit(select(g)+(select(1) if g<5 else [])+select(i)+['a']*5,APUI.wrap(body)[0])
 if g<5:
  assert len(m.solvers(g))==len(m.codes[g].split())
  for i,(title,tip,code) in enumerate(m.solvers(g)):
   visit(select(g)+select(0)+select(i)+inputs[code],'Up prev')
visit(select(8)+['a','a'],'25 MCQs')
visit(select(9)+['a','a'],'Math notation')
visit(select(10),'Quit')
visit(select(3)+select(2)+['34.8','7.9','53','6.5','a','a','a'],'Mean X+Y = 87.8')
with patch.object(m,'ask',side_effect=[34.8,7.9,53,6.5]):
 answer=m.combine('M0')
 assert 'Mean X-Y = -18.2' in answer and 'Mean Y-X = 18.2' in answer
 assert 'Variance = 104.66' in answer and APUI.fmt(104.66**.5) in answer
with patch.object(m,'ask',side_effect=[1,0,2,0]):
 assert 'Variance = 0' in m.combine('M0')
with patch.object(m,'ask',side_effect=[1,-2]):
 try:m.combine('M0')
 except ValueError:pass
 else:raise AssertionError("negative SD accepted")
assert len(routes)==171
print('Midterm desktop passed',len(routes))
if __name__=='__main__':
 import arm_replay as arm
 driver=arm.driver.split('keys=iter(')[0] + """keys=iter(['a'])
builtins.input=lambda prompt:next(keys)
from MIDTERM import *
import MIDTERM
printer=print"""+arm.driver.split('printer=print')[1].replace('APRUN.start()','MIDTERM.start()')
 result=arm.run(driver,routes=routes)
 print(result[-350:])
 assert 'AP STATS MIDTERM' in result and '1A Data & graphs' in result
 assert 'ARM PASS 171' in result
