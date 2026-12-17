import sys,io,contextlib
from unittest.mock import patch
sys.path.insert(0,'evo')
import APUI,APRUN,APINDEX,APTOOLS
from cases import cases
def select(i):
 return ['s']*i+['']
def replay(g,i,code,out=None):
 args=iter(cases[code].split())
 path=iter(select(g)+select(0)+select(i))
 buf=io.StringIO()
 waiting=[]
 def answer(prompt):
  action=next(path,None)
  if action!=None:return action
  if waiting:return waiting.pop(0)
  page=buf.getvalue().split('\n\n\n\n')[-1]
  if 'Blank back' in page:return next(args)
  if any(row.startswith('>') for row in page.splitlines()):
   waiting.extend(select(int(next(args))))
   return waiting.pop(0)
  assert 'Check inputs' not in page and APUI.notation(APTOOLS.tools[g][i][0])[:18] in page,(code,page)
  assert next(args,None)==None,code
  waiting.extend(['a']*5)
  return 'a'
 recorded=[]
 def record(prompt):
  value=answer(prompt)
  recorded.append(value)
  return value
 with patch('builtins.input',side_effect=record),contextlib.redirect_stdout(buf):
  APRUN.start()
 if out is not None:out.append(recorded)
 return recorded
def solver_inputs():
 inputs={}
 for g,tools in enumerate(APTOOLS.tools):
  for i,(title,tip,code) in enumerate(tools):
   path=replay(g,i,code)
   for _ in range(3):path=path[path.index('')+1:]
   inputs[code]=path
 return inputs
def build_routes():
 routes=[]
 def check(route,expect):
  routes.append(route+['a']*7)
  stream=io.StringIO()
  with patch('builtins.input',side_effect=route+['a']*7),contextlib.redirect_stdout(stream):
   APRUN.start()
  s=stream.getvalue()
  assert expect in s and 'Check inputs' not in s and 'Missing module' not in s,(route,expect,s[-500:])
 n=0
 for g,topics in enumerate(APINDEX.topics):
  for i,(name,ids,codes) in enumerate(topics):
   check(select(g)+select(2)+select(i)+[''],APUI.wrap(APRUN.library(g)[ids[0]][1])[0])
   n+=1
 for g in range(8):
  for i,(name,body) in enumerate(APRUN.library(g)):
   check((select(g)+select(1) if g<5 else select(g))+select(i),APUI.wrap(body)[0])
 for g,tools in enumerate(APTOOLS.tools):
  for i,(title,tip,code) in enumerate(tools):replay(g,i,code,routes)
 return routes,n
if __name__=='__main__':
 sequences,n=build_routes()
 print(n,'topics,',sum(len(APRUN.library(g)) for g in range(8)),'cards and',sum(map(len,APTOOLS.tools)),'solver menu entries passed')
