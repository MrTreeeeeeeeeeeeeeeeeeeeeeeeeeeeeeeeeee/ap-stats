from APUI import *

def run(code):
 i=int(code[1:])
 k=code[0]
 if k=="D":
  from APDATA import data
  return data(i)
 if k=="R":
  from APDATA import reg
  return reg(i)
 if k=="P":
  from APPROB import prob
  return prob(i)
 if k=="S":
  from APPROB import sample
  return sample(i)
 if k=="G":
  from APEXTRA import graph
  return graph(i)
 if k=="X":
  from APEXTRA import extra
  return extra(i)
 from APINF import inference,table,plan
 if k=="I":return inference(i//2,i%2)
 if k=="C":return table(i)
 if k=="N":return plan(i)

def library(g):
 if g==0:import APONE as book
 if g==1:import APTWO as book
 if g==2:import APTHREE as book
 if g==3:import APFOUR as book
 if g==4:import APFIVE as book
 if g==5:import APWRITE as book
 if g==6:import APSHEET as book
 if g==7:import APSTUDY as book
 return book.cards

def browse(title,items):
 labels=[t[0] for t in items]
 tips=[t[1] for t in items]
 i=0
 while True:
  i=menu(title,labels,tips,i)
  if i<0:return
  if len(items[i])==2:show(labels[i],tips[i])
  else:
   try:
    s=run(items[i][2])
    show(labels[i],s)
   except Cancel:pass
   except (ValueError,ZeroDivisionError,OverflowError) as e:
    show("Check inputs",str(e)+"\nCheck counts, variation and denominator.")
   except MemoryError:show("Memory","Restart and use fewer observations.")

def bytopic(g,tools):
 from APINDEX import topics
 cards=library(g)
 labels=[a for a,b,c in topics[g]]
 tips=[cards[b[0]][1] for a,b,c in topics[g]]
 i=0
 while True:
  i=menu("U"+str(g+1)+" / Topics",labels,tips,i)
  if i<0:return
  title,ids,codes=topics[g][i]
  items=[cards[k] for k in ids]
  items+=[t for t in tools[g] if t[2] in codes]
  browse(title,items)

def diagnostic():
 try:
  from APINDEX import topics
  from APTOOLS import tools
  import APDATA,APPROB,APINF,APEXTRA
  from APMATH import sf,inv,chi,binom,fit,randtools
  n=sum([len(library(i)) for i in range(8)])
  check(n==178 and sum([len(g) for g in topics])==55,"Check study files")
  check(sum([len(g) for g in tools])==58,"Check APTOOLS")
  for a,b in [(sf(1),.158655254),(inv(.975,9),2.26215716),(chi(2,2),.36787944),(binom(10,.5,3)[0],.1171875),(fit([1,2,3],[2,4,6])[1],2)]:
   check(abs(a-b)<.00001,"Math check failed")
  u,k=randtools()
  check(0<=u()<1 and 1<=k(1,6)<=6,"Random check failed")
  s="PASS: modules, content, math and random.\n"
  s+="Key API: "+("found" if wait_key else "number mode")+"\n"
  try:
   from ti_system import recall_list
   s+="List API found."
  except ImportError:s+="Use comma lists."
  return s
 except MemoryError:return "Low memory. Restart and open one section at a time."
 except Exception as e:return "Check failed: "+str(e)

def start():
 from APTOOLS import tools
 setup()
 home=["1 Data & study design","2 Probability & RVs","3 Proportions & chi^2","4 Means & paired data","5 Regression","FRQ sentences","On formula sheet","Memorize & extras","Help / how to use","Quit"]
 tips=["One-variable data and collecting data. Explore distributions, sampling and experiments.","Probability, random variables and probability distributions. Includes normal, binomial and two-way tables.","Inference for categorical data. Choose proportions for a binary outcome or chi-square for a table.","Inference for quantitative data. Choose paired for repeated measurements, independent for separate groups.","Regression analysis. Use x to predict y and check the residuals.","Replace brackets with the population, variables, units and numbers from your problem.","Equations printed on pages 228 and 229 of the Fall 2026 course guide. ASCII uses ^ for powers and * for multiply.","Useful off-sheet rules and shortcuts. Some are optional extensions. Check what your teacher expects.","Highlight a row. Open Help for its meaning. With number controls type 8 up, 2 down, 6 next page, 4 help, 0 back then Enter. Enter alone selects. Use commas for lists and decimals for probabilities. Blank input cancels. Write the context yourself and verify conditions.","Close AP Stats."]
 g=0
 while True:
  g=menu("AP STATS 26-27",home,tips,g)
  if g<0 or g==9:return
  try:
   if g==8:
    item=menu("Help",["Using AP Stats","Calculator self-check"],[tips[g],"Load all modules and check example answers. Leaves your lists unchanged."])
    if item==0:show("Using AP Stats",tips[g])
    if item==1:show("Self-check",diagnostic())
   elif g>=5:browse(home[g],library(g))
   else:
    j=0
    while True:
     j=menu(home[g],["Solve / show work","Concepts & conditions","By course topic"],[tips[g],"Read definitions, reasoning and checks for this unit.","Find a topic by number and open related notes and solvers."],j)
     if j<0:break
     if j==0:browse("U"+str(g+1)+" / Solve",tools[g])
     elif j==2:bytopic(g,tools)
     else:browse("U"+str(g+1)+" / Study",library(g))
  except ImportError as e:show("Missing module",str(e)+" Transfer all files.")
  except MemoryError:show("Memory","Restart and open the desired section first.")
