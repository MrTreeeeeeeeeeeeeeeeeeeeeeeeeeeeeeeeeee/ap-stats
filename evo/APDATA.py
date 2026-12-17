from APUI import *
from APMATH import *

def one(x):
 n=len(x)
 check(n>1,"Need 2+ values")
 a,m,b=quart(x)
 l=a-1.5*(b-a)
 u=b+1.5*(b-a)
 out=[v for v in x if v<l or v>u]
 z=[v for v in x if l<=v<=u]
 return (row("n",n)+row("sum",sum(x))+row("sum x^2",sum([v*v for v in x]))+row("mean=sum/n",avg(x))+row("sample s",sd(x))+row("variance s^2",sd(x)**2)+row("pop SD",sd(x)*sqrt((n-1)/n))+"Min,Q1,Med,Q3,Max\n"+seq([min(x),a,m,b,max(x)])+"\n"+row("range",max(x)-min(x))+row("IQR=Q3-Q1",b-a)+"Fences Q1/Q3 +/-1.5 IQR\n"+seq([l,u])+"\nWhiskers "+seq([min(z),max(z)])+"\nOutliers "+(seq(out) or "none")+"\nUse median and IQR for skew or outliers. Give units.")

def data(i):
 if i==0:return one(vec("Data"))
 if i==1:
  x=vec("Values")
  f=vec("Frequencies")
  check(len(x)==len(f),"Match lists")
  check(all([b>=0 and int(b)==b for b in f]),"Whole counts only")
  check(sum(f)<=1000,"Total n<=1000")
  y=[]
  for a,b in zip(x,f):y+=[a]*int(b)
  return one(y)
 if i==2:
  x=vec("Data")
  k=ask("Target value")
  a=len([v for v in x if v<k])
  b=x.count(k)
  return row("100*below/n",100*a/len(x))+row("100*at or below/n",100*(a+b)/len(x))+"Check the tie rule in the question."
 if i==3:
  a=ask("Old center")
  b=ask("Old SD or IQR","s")
  c=ask("Add a in a+bX")
  d=ask("Scale b")
  return row("a+b*center",c+d*a)+row("abs(b)*spread",abs(d)*b)+"Negative b reverses the order."
 if i==4:
  f=vec("Category counts")
  check(min(f)>=0 and sum(f)>0 and all([v==int(v) for v in f]),"Invalid counts")
  return row("Total",sum(f))+"Percent = 100*count/N\n"+seq([100*x/sum(f) for x in f])+"\nPie angles (degrees)\n"+seq([360*x/sum(f) for x in f])
 if i==5:
  x=vec("Data")
  a=ask("First left edge")
  w=ask("Bin width","s")
  check(a<=min(x) and (max(x)-a)/w+1e-12<60,"Cover data in <=60 bins")
  counts=[0]*(int((max(x)-a)/w+1e-12)+1)
  for v in x:counts[int((v-a)/w+1e-12)]+=1
  s="Left edge included. Width "+fmt(w)+"\n"
  for j,v in enumerate(counts):
   s+=fmt(a+j*w)+" "+str(v)+" "+"#"*int(10*v/max(counts))+"\n"
  return s
 if i==6:
  random,randint=randtools()
  n=ask("Population size","n")
  k=ask("How many labels?","n")
  check(k<=n and k<=500,"k<=N and k<=500")
  x=[]
  while len(x)<k:
   a=randint(1,n)
   if a not in x:x.append(a)
  return "Label units 1 to "+str(n)+". Draw without replacement.\n"+seq(x)+"\nFor two treatments assign these to A, the rest to B."
 if i==7:
  x=vec("Group A")
  y=vec("Group B")
  check(min(len(x),len(y))>1,"Need 2+ per group")
  s="A, B respectively\n"
  for v in [x,y]:
   a,m,b=quart(v)
   s+=row("median",m)+row("IQR",b-a)+row("mean",avg(v))+row("s",sd(v))
  return s+row("mean A-B",avg(x)-avg(y))+"Compare both shapes and outliers from the plots."

def reg(i):
 if i==0:
  x=vec("Explanatory x")
  y=vec("Response y")
  check(len(x)==len(y) and len(x)>1,"Need matching pairs")
  a,b,r=fit(x,y)
  e=[v-a-b*u for u,v in zip(x,y)]
  ss=sum([t*t for t in e])
  s=row("xbar",avg(x))+row("ybar",avg(y))+row("sx",sd(x))+row("sy",sd(y))+"x range "+seq([min(x),max(x)])+"\n"
 elif i==1:
  u=ask("x mean")
  v=ask("y mean")
  r=ask("Correlation r")
  check(abs(r)<=1,"Need -1 to 1")
  sx=ask("x SD","s")
  sy=ask("y SD","s")
  b=r*sy/sx
  a=v-b*u
  s=""
 else:
  a=ask("Intercept a")
  b=ask("Slope b")
  x=ask("Predict at x")
  p=a+b*x
  s="yhat="+fmt(a)+"+("+fmt(b)+")*"+fmt(x)+"\n"+row("Predicted y",p)
  if i==3:
   y=ask("Observed y")
   s+=row("e=y-yhat",y-p)+("Above line" if y>p else "Below line" if y<p else "On line")
  return s+"\nAvoid predicting outside the observed x range."
 s+=row("r",r)+row("b=r*sy/sx",b)+row("a=ybar-b*xbar",a)+"yhat="+fmt(a)+"+("+fmt(b)+")x\nFor each extra x unit, predicted y changes by "+fmt(b)+" units on average. "+fmt(100*r*r)+"% of variation in y is explained by the linear model using x.\n"
 if i==0:
  s+="Predicted y\n"+seq([a+b*t for t in x])+"\nResiduals y-yhat\n"+seq(e)+"\n"+row("SSE",ss)
  if len(x)>2:s+=row("sqrt(SSE/(n-2))",sqrt(ss/(len(x)-2)))
 return s

