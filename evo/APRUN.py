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
    s=solve(run,items[i][2],labels[i])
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
  from APMATH import sf,inv,chi,binom,fit,randtools
  # Check the index without keeping all study modules in the Evo heap.
  check(sum([len(g) for g in topics])==55,"Check study files")
  check(sum([len(g) for g in tools])==58,"Check APTOOLS")
  for a,b in [(sf(1),.158655254),(inv(.975,9),2.26215716),(chi(2,2),.36787944),(binom(10,.5,3)[0],.1171875),(fit([1,2,3],[2,4,6])[1],2)]:
   check(abs(a-b)<.00001,"Math check failed")
  u,k=randtools()
  check(0<=u()<1 and 1<=k(1,6)<=6,"Random check failed")
  s="PASS: index, tools, math and random.\n"
  s+="Key API: "+("found" if wait_key else "desktop")+"\n"
  try:
   from ti_system import recall_list
   s+="List API found."
  except ImportError:s+="Use comma lists."
  return s
 except MemoryError:return "Low memory. Restart and open one section at a time."
 except Exception as e:return "Check failed: "+str(e)

def start():
 from APTOOLS import tools
 home=["Data & study design","Probability & RVs","Proportions, chi^2","Means & paired data","Regression","FRQ sentences","On formula sheet","Memorize & extras","Help / how to use","Quit"]
 tips=["One-variable data and collecting data. Explore distributions, sampling and experiments.","Probability, random variables and probability distributions. Includes normal, binomial and two-way tables.","Inference for categorical data. Choose proportions for a binary outcome or chi-square for a table.","Inference for quantitative data. Choose paired for repeated measurements, independent for separate groups.","Regression analysis. Use x to predict y and check the residuals.","Replace brackets with the population, variables, units and numbers from your problem.","Equations printed on pages 228 and 229 of the Fall 2026 course guide. ASCII uses ^ for powers and * for multiply.","Useful off-sheet rules and shortcuts. Some are optional extensions. Check what your teacher expects.","Up and Down move. Right or Enter selects. Left goes back. Press 2nd for help on the highlighted item. Type digits and confirm with Enter. DEL erases, CLEAR resets, Left goes back. Use commas or Down for lists. Write the context yourself and verify conditions.","Close AP Stats."]
 g=0
 while True:
  g=menu("AP STATS 26-27",home,tips,g)
  if g<0 or g==9:return
  try:
   if g==8:
    item=menu("Help",["Using AP Stats","Calculator self-check","Math notation"],[tips[g],"Check the index, solver list and example answers. Leaves your lists unchanged.","Preview native Greek letters or use plain words."])
    if item==0:show("Using AP Stats",tips[g])
    if item==1:show("Self-check",diagnostic())
    if item==2:symbol_menu()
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
# Short field labels and working equations. APUI draws the math symbols.
equations={
"D0":"xbar=sum(x)/n","D1":"xbar=sum(x*f)/sum(f)",
"D2":"rank%=100*count(<=x)/n","D3":"new=a+b*old",
"D4":"%=100*count/total","D5":"right=left+width",
"D6":"k of N, no repeats","D7":"gap=mean A-mean B",
"G0":"1 dot = 1 value","G1":"point=(x,y)","G2":"e=y-yhat",
"G3":"IQR=Q3-Q1","G4":"value=10*stem+leaf",
"R0":"yhat=a+b*x","R1":"b=r*sy/sx","R2":"yhat=a+b*x","R3":"e=y-(a+b*x)",
"P0":"z=(x-mu)/sigma","P1":"mu=n*p",
"P2":"mu=sum(x*p)","P3":"P(or)=P(A)+P(B)-P(both)",
"P4":"P(A|B)=P(A,B)/P(B)","P5":"P(X>=k)~hits/runs",
"P6":"area=P(T<=t)","P7":"p=P(chi^2>=x)",
"P8":"P(X>=1)=1-(1-p)^n","P9":"nCk=n!/(k!*(n-k)!)",
"P10":"z=(x-mu)/sigma","P11":"x=mu+z*sigma","P12":"P(a<=X<=b)=sum(p_i)",
"S0":"SD=sqrt(p*(1-p)/n)","S1":"gap=p1-p2",
"S2":"SD(xbar)=sigma/sqrt(n)","S3":"gap=mu1-mu2",
"I0":"CI=phat +/- z*SE","I1":"z=(phat-p0)/SE",
"I2":"CI=phat1-phat2 +/- z*SE","I3":"z=(phat1-phat2)/SE",
"I4":"CI=xbar +/- t*SE","I5":"t=(xbar-mu0)/SE",
"I6":"CI=dbar +/- t*SE","I7":"t=(dbar-mu0)/SE",
"I8":"CI=xbar1-xbar2 +/- t*SE","I9":"t=(xbar1-xbar2)/SE",
"C0":"%=100*cell/total","C1":"chi^2=sum (O-E)^2/E",
"N0":"n=(z*sigma/ME)^2","N1":"n=p*(1-p)*(z/ME)^2",
"X0":"ME=(high-low)/2","X1":"beta=1-power","X2":"P=overlap/(b-a)",
"X3":"Power=P(reject|p1)","X4":"gap=mean1-mean2","X5":"R^2=r*r",
"X6":"x=n*mean-sum(known)","X7":"low <= claim <= high"
}

names={
"Mean":"mu = mean","SD":"sigma = standard dev.",
"Mean X":"mu X = mean X","SD X":"sigma X = SD X",
"Mean Y":"mu Y = mean Y","SD Y":"sigma Y = SD Y",
"Known mean":"mu = known mean","Known SD":"sigma = known SD",
"Known x":"x = raw score","x":"x = raw score","z":"z = standard score",
"Population p":"p = population rate","Population mean":"mu = population mean",
"Population SD":"sigma = population SD","Sample size":"n = sample size",
"Data":"x = data values","Values":"x = data values","Frequencies":"f = counts",
"Target value":"x = target value","Add a in a+bX":"a = shift",
"Scale b":"b = multiplier","Population size":"N = population size",
"How many labels?":"k = sample size","Predict at x":"x = predictor value",
"x data":"x = data values","y data":"y = response values",
"Explanatory x":"x = predictor values","Response y":"y = response values",
"Intercept a":"a = intercept","Slope b":"b = slope","Observed y":"y = actual value",
"x mean":"xbar = predictor mean","y mean":"ybar = response mean",
"x SD":"sx = predictor SD","y SD":"sy = response SD",
"Correlation r":"r = correlation",
"Trials n":"n = trial count","Success p":"p = success chance",
"Successes k":"k = success count","Upper h":"h = upper count",
"Outcomes":"x = possible values","Probabilities":"p = probabilities",
"Intersection":"P(both)","Union":"P(either or both)",
"Trials per run":"n = trials per run","At least k":"k = minimum count",
"Degrees freedom":"df = degrees freedom","df":"df = degrees freedom",
"Chi-square":"x = chi-square value","Independent tries":"n = trial count",
"Total choices":"n = available items","How many picked":"k = items picked",
"Lower a":"a = lower bound","Upper b":"b = upper bound",
"Null proportion":"p0 = null rate","True proportion":"p1 = true rate",
"Alpha":"alpha = significance","Alpha e.g. .05":"alpha = significance",
"Confidence e.g. .95":"C = confidence level","Max margin":"ME = max error",
"Planning SD":"sigma = estimated SD","Prior p or .5":"p = prior rate",
"Uniform min":"a = minimum","Uniform max":"b = maximum",
"Area left of x":"P(X <= x)","Left area":"P(X <= cutoff)",
"Final count n":"n = total count","Known n-1 values":"Known values",
"Lower endpoint":"low = lower end","Upper endpoint":"high = upper end",
"From":"Lower bound","To":"Upper bound","Claimed value":"Claim to check"
}

def field(code,label,answers):
 eq=equations.get(code,"")
 name=names.get(label,label)
 if label=="Null value":name=("p0 = claimed rate" if code=="I1" else "mu0 = claimed mean")
 if label.startswith("Sample n"):name="n"+label[-1]+" = sample size"
 for prefix,symbol,meaning in (("Sample size","n","sample size"),("Successes x","x","success count"),("Sample mean","xbar","sample mean"),("Sample SD","s","sample SD")):
  if label.startswith(prefix):
   suffix=label[-1] if label[-1].isdigit() else ""
   name=symbol+suffix+" = "+meaning
   if code in ("I6","I7"):
    name={"n":"n = pair count","xbar":"dbar = mean difference","s":"sd = difference SD"}[symbol]
   if code in ("I0","I1","I2","I3"):eq="phat=x/n"
 if label in ("x","Left area","Lower bound","Upper bound"):
  if code=="P6" and label=="x":name="t = test value"
  if code=="P6" and label=="Left area":name="P(T <= cutoff)"
  if code.startswith("S") and label=="x":name="x = sample cutoff"
  if answers and answers[-1][1]==None:
   i=answers[-1][0]
   if code=="P6":eq="area=P(T<=t)" if i==0 else "area=P(T>=t)"
   if i==4:eq="cutoff=invT(area,df)" if code=="P6" else "x=mu+z*sigma"
  if label in ("Lower bound","Upper bound"):
   v="T" if code=="P6" else "X"
   eq="P(low<="+v+"<=high)"
   for w,raw in answers:
    if raw==None and w==3:eq="1-P(low<="+v+"<=high)"
 if code=="P10" and label=="z":eq="x=mu+z*sigma"
 if code=="P11":
  if label=="Known mean":eq="sigma=(x-mu)/z"
  if label=="Known SD":eq="mu=x-z*sigma"
 if code=="P1":
  if label=="Upper h":eq="P(k<=X<=h)"
  if label=="Successes k":eq="P(X=k)=binompdf(n,p,k)"
 if code=="P0" and label=="x" and answers:eq="P(X<=x)" if answers[-1][0]==0 else "P(X>=x)"
 if code=="P3" and label=="P(A given B)":eq="P(A|B)=P(both)/P(B)"
 if code=="P4" and label.startswith("P(B given"):eq="P(path)=P(start)*P(next)"
 if code in ("S1","S3") and label.startswith("Population"):
  group="1" if len(answers)<(2 if code=="S1" else 3) else "2"
  name=name.replace(" = ",group+" = ")
 if code=="R1" and label in ("x mean","y mean"):eq="a=ybar-b*xbar"
 if code in ("G1","G2") and label=="x data":name="x = predictor values"
 if code in ("I6","I7"):
  if label.startswith("Values"):name="d = paired differences"
  if label in ("First list","Second list"):eq="d=first-second"
 if label.startswith("Values "):
  if code not in ("I6","I7"):name="Group "+label[-1]+" data" if label[-1].isdigit() else "Sample data"
 return name,eq


