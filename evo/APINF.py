from APUI import *
from APMATH import *

def level():
 return ask("Confidence e.g. .95","a","Use .95 for a 95% interval. The remaining area is split between the tails.")

def alpha():
 return ask("Alpha e.g. .05","a","Chance of rejecting a true null, set before the test.")

def tail():
 return choose("Alternative",["Less than","Greater than","Different"],["Left tail. Look for a decrease.","Right tail. Look for an increase.","Two tails. Look for either direction."])

def decision(p,a,claim,ok):
 s=row("p-value",p)+row("alpha",a)
 if not ok:return s+"Conditions failed. Do not rely on this p-value."
 if p<=a:return s+"p <= alpha. Reject H0. Convincing evidence for "+claim+"."
 return s+"p > alpha. Fail to reject H0. Insufficient evidence for "+claim+"."

def inference(kind,test):
 prop=kind<2
 pair=kind==3
 two=kind in (1,4)
 param=["p","p1-p2","mu","muD","mu1-mu2"][kind]
 name=["one proportion z","two proportion z","one mean t","paired t","two mean Welch t"][kind]
 s=name+(" test" if test else " interval")+"\nDefine "+param+" for the population in context.\nCheck random sampling or assignment. For sampling without replacement check N>=10n per group.\n"
 if two:s+="Independent groups, 1 minus 2.\n"
 if pair:s+="Use independent pairs. D=first-second.\n"
 ok=True
 data=[]
 for j in range(1+int(two)):
  g=str(j+1) if two else ""
  if prop:
   n=ask("Sample size n"+g,"n","Number of cases in this group.")
   x=ask("Successes x"+g,"c","How many cases have the trait?")
   check(x<=n,"Successes exceed n")
   m=x/n
   v=m*(1-m)
   s+=row("pHat"+g+"="+str(x)+"/"+str(n),m)
  else:
   choices=["Summary n,mean,s","Raw data"]
   if pair:choices=["Summary of D","Differences","Two paired lists"]
   mode=choose("Input "+g,choices)
   if mode:
    z=vec("First list" if mode==2 else "Values "+g)
    if mode==2:
     y=vec("Second list")
     check(len(y)==len(z),"Match pairs")
     z=[a-b for a,b in zip(z,y)]
     s+="Differences "+seq(z)+"\n"
    n=len(z)
    check(n>1,"Need 2+ values")
    m=avg(z)
    d=sd(z)
   else:
    n=ask("Sample size "+g,"n")
    check(n>1,"Need n>=2")
    m=ask("Sample mean "+g)
    d=ask("Sample SD "+g)
    check(d>=0,"Negative SD")
   v=d*d
   s+=row("n"+g,n)+row("mean"+g,m)+row("s"+g,d)
   if n<30:s+="Small sample. Check for approximate normality, no strong skew or outliers.\n"
   else:s+="n>=30. Check for extreme skew or outliers.\n"
  data.append((n,m,v))
 n,m,v=data[0]
 est=m
 df=0
 if two:est-=data[1][1]
 if test:
  h=0
  if not two:h=ask("Null value","a" if prop else "")
  t=tail()
  al=alpha()
  claim=param+[" < "," > "," != "][t]+fmt(h)
  s+="H0 "+param+" = "+fmt(h)+"\nHa "+claim+"\n"
 if prop:
  if test:
   q=h
   if two:
    q=sum([round(a*b) for a,b,c in data])/sum([a for a,b,c in data])
    s+=row("Pool=sum x/sum n",q)
  var=0
  for a,b,c in data:
   if test:b=q
   s+=("Expected " if test else "Observed ")+seq([a*b,a*(1-b)])+"\n"
   if min(a*b,a*(1-b))<10-1e-10:ok=False
   var+=b*(1-b)/a
  s+=("All counts >=10.\n" if ok else "STOP count below 10.\n")
  se=sqrt(var)
  s+=("SE=sqrt(sum p(1-p)/n)\n" if two else "SE=sqrt(p(1-p)/n)\n")+row("Variance used",var)
 elif two:
  a,b,c=data[1]
  check(v+c>0,"Zero standard error")
  se,df=welch(sqrt(v),n,sqrt(c),a)
  s+="SE=sqrt(s1^2/n1+s2^2/n2)\n"+row("s1^2/n1",v/n)+row("s2^2/n2",c/a)
 else:
  se=sqrt(v/n)
  df=n-1
  s+="SE="+fmt(sqrt(v))+"/sqrt("+str(n)+")\n"
 if df:s+=row("df",df)
 s+=row("estimate",est)+row("SE",se)
 if not se:return s+"Zero SE. Procedure unavailable."
 stat="t" if df else "z"
 if test:
  z=(est-h)/se
  p=[sf(-z,df),sf(z,df),2*sf(abs(z),df)][t]
  s+=stat+"=("+fmt(est)+"-"+fmt(h)+")/"+fmt(se)+"\n"+row(stat,z)+["Left tail","Right tail","Two tails"][t]+"\n"
  s+=decision(p,al,claim,ok)
  if ok:s+="\nIf H0 holds, the chance of a result at least this extreme in the Ha direction(s) is "+fmt(100*p)+"%."
 else:
  c=level()
  k=inv((1+c)/2,df)
  e=k*se
  s+=row(stat+"*",k)+row("ME=critical*SE",e)+fmt(est)+" +/- "+fmt(k)+"*"+fmt(se)+"\n"
  bounds="("+seq([est-e,est+e])+")"
  if ok:s+="We are "+fmt(100*c)+"% confident that "+bounds+" captures the true "+param+" [in context, with units]."
  else:s+=bounds+" is unreliable."
 return s

def table(test):
 r=ask("Number of rows","n")
 check(2<=r<=20,"Use 2 to 20 rows")
 x=[]
 for i in range(r):
  a=vec("Row "+str(i+1)+" counts")
  check(len(a)>=2 and (not x or len(a)==len(x[0])) and all([v>=0 and int(v)==v for v in a]),"Equal width, whole counts")
  x.append(a)
 c=len(a)
 rows=[sum(a) for a in x]
 cols=[sum([a[j] for a in x]) for j in range(c)]
 n=sum(rows)
 check(min(rows+cols)>0,"Empty row or column")
 s=row("N",n)+"Row totals "+seq(rows)+"\nColumn totals "+seq(cols)+"\n"
 if not test:
  s+="Marginal row % "+seq([100*v/n for v in rows])+"\nMarginal col % "+seq([100*v/n for v in cols])+"\n"
  for i,a in enumerate(x):
   s+="Row "+str(i+1)+"\nJoint % "+seq([100*v/n for v in a])+"\nWithin row % "+seq([100*v/rows[i] for v in a])+"\nWithin cols % "+seq([100*v/w for v,w in zip(a,cols)])+"\n"
  return s
 mode=choose("Chi-square",["Independence","Homogeneity"],["One sample, two categorical variables.","Compare a categorical response across groups."])
 al=alpha()
 claim=["an association","a distribution difference"][mode]
 s+=["H0 variables independent.","H0 same distribution across groups."][mode]+"\nHa "+claim+".\nCheck random selection or assignment, independent cases, Npop>=10n if sampling without replacement.\nE=row*col/N\nParts=(O-E)^2/E\n"
 val=0
 ok=True
 for i,a in enumerate(x):
  e=[rows[i]*v/n for v in cols]
  if min(e)<=5+1e-10:ok=False
  u=[(v-w)**2/w for v,w in zip(a,e)]
  val+=sum(u)
  s+="E "+seq(e)+"\nParts "+seq(u)+"\n"
 df=(r-1)*(c-1)
 s+=("All E>5.\n" if ok else "Check E<=5 (3.14).\n")
 return s+row("df=(r-1)(c-1)",df)+row("chi^2=sum parts",val)+"Right tail\n"+decision(chi(val,df),al,claim,ok)

def plan(prop):
 k=inv((1+level())/2)
 e=ask("Max margin","s")
 if prop:
  p=ask("Prior p or .5","a","Use .5 for the most conservative size if p is unknown.")
  v=p*(1-p)
  s="n=p(1-p)(z*/ME)^2\n"
 else:
  v=ask("Planning SD","s")**2
  s="Approx n=(z*SD/ME)^2\n"
 n=v*(k/e)**2
 if not prop:n=max(2,n)
 return s+row("z*",k)+row("Before rounding",n)+row("Round up",ceil(n))+"Check sampling conditions separately."


