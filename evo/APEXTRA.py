from APUI import *
from APMATH import *

def graph(i):
 x=vec("x data")
 if i==3:
  check(len(x)>1,"Need 2+ values")
  a,m,b=quart(x)
  d=1.5*(b-a)
  y=[v for v in x if a-d<=v<=b+d]
  lo=min(x)
  hi=max(x)
  def pos(v):
   if hi==lo:return 10
   return int(round(20*(v-lo)/(hi-lo)))
  line=[" "]*21
  for j in range(pos(min(y)),pos(max(y))+1):line[j]="-"
  for v in x:
   if v<min(y) or v>max(y):line[pos(v)]="*"
  for v,c in zip([min(y),max(y),a,b,m],"||[]:"):line[pos(v)]=c
  return "".join(line)+"\n[Q1 :median Q3]\n* outlier\nWhiskers "+seq([min(y),max(y)])+"\nBox "+seq([a,m,b])+"\nScale "+seq([lo,hi])+"\nClose marks may overlap."
 if i==4:
  check(all([v>=0 and v==int(v) for v in x]),"Whole values >=0")
  y=sorted([int(v) for v in x])
  check(y[-1]//10-y[0]//10<=60,"Too many stems")
  s="Key 2 | 3 means 23\n"
  for k in range(y[0]//10,y[-1]//10+1):
   s+=str(k)+" | "+"".join([str(v%10) for v in y if v//10==k])+"\n"
  return s
 if i==0:
  z=sorted(x)
  s="Dot plot, 1 dot per case\n"
  for j,v in enumerate(z):
   if j==0 or v!=z[j-1]:s+=fmt(v)+" "+"."*z.count(v)+"\n"
  return s
 y=vec("y data")
 check(len(x)==len(y) and len(x)>1,"Need aligned pairs")
 if i==2:
  a,b,r=fit(x,y)
  y=[v-a-b*u for u,v in zip(x,y)]
 lo=min(y+[0]) if i==2 else min(y)
 hi=max(y+[0]) if i==2 else max(y)
 grid=[[" "]*20 for j in range(5)]
 def index(v,l,h,n):
  if h==l:return n//2
  return int(round(n*(v-l)/(h-l)))
 if i==2:grid[index(0,lo,hi,4)]=["-"]*20
 for u,v in zip(x,y):
  a=index(u,min(x),max(x),19)
  b=index(v,lo,hi,4)
  grid[b][a]="+" if grid[b][a] in ("*","+") else "*"
 return "\n".join(["|"+"".join(t)+"|" for t in grid[::-1]])+"\n+ means overlap\nx "+seq([min(x),max(x)])+"\nvertical "+seq([lo,hi])+"\nCoarse sketch. Check the full plot before interpreting."

def extra(i):
 if i==0:
  a=ask("Lower endpoint")
  b=ask("Upper endpoint")
  check(a<b,"Need lower < upper")
  return row("Estimate=(L+U)/2",(a+b)/2)+row("ME=(U-L)/2",(b-a)/2)+row("Width",b-a)
 if i==1:
  p=ask("Power","p")
  return row("beta=1-power",1-p)+"Chance of failing to reject H0 at this particular alternative."
 if i==2:
  a=ask("Uniform min")
  b=ask("Uniform max")
  c=ask("From")
  d=ask("To")
  check(b>a and d>=c,"Check endpoints")
  return row("Mean",(a+b)/2)+row("Density",1/(b-a))+row("Overlap/width",max(0,min(b,d)-max(a,c))/(b-a))
 if i==3:
  p=ask("Null proportion","a")
  q=ask("True proportion","a")
  n=ask("Sample size","n")
  a=ask("Alpha","a")
  t=choose("Alternative",["p < null","p > null","p != null"])
  k=inv(1-a/(1+int(t==2)))
  e=k*sqrt(p*(1-p)/n)
  s=sqrt(q*(1-q)/n)
  l=sf((q-p+e)/s)
  r=sf((p+e-q)/s)
  w=[l,r,l+r][t]
  m="Normal approximation\n"
  if n*min(p,q,1-p,1-q)<10-1e-10:m+="Small counts. Unreliable.\n"
  if t!=1:m+=row("Reject below",p-e)
  if t!=0:m+=row("Reject above",p+e)
  return m+row("Power at true p",w)+row("beta",1-w)
 if i==4:
  random,randint=randtools()
  a=vec("Group 1")
  b=vec("Group 2")
  reps=ask("Repetitions","n")
  x=a+b
  n=len(a)
  check(reps*len(x)<=200000,"Max 200000 draws")
  d=avg(a)-avg(b)
  count=0
  for j in range(reps):
   for k in range(len(x)-1,0,-1):
    h=randint(0,k)
    x[k],x[h]=x[h],x[k]
   if abs(avg(x[:n])-avg(x[n:]))>=abs(d)-1e-12:count+=1
  return row("Mean 1 - mean 2",d)+"Shuffle labels under no treatment effect. Compare absolute differences.\n"+row("As extreme",count)+row("Two-sided fraction",count/reps)
 if i==5:
  r=ask("Correlation r")
  check(abs(r)<=1,"r between -1 and 1")
  return row("r^2",r*r)+fmt(100*r*r)+"% of variation in y is explained by the fitted linear relationship with x."
 if i==6:
  n=ask("Final count n","n")
  x=vec("Known n-1 values")
  check(len(x)==n-1,"Need n-1 values")
  m=ask("Target mean")
  return row("n*mean-sum(known)",n*m-sum(x))
 if i==7:
  a=ask("Lower endpoint")
  b=ask("Upper endpoint")
  h=ask("Claimed value")
  check(a<b,"Check endpoints")
  if a<=h<=b:return fmt(h)+" lies in the interval. This value is plausible at this confidence level. The data do not establish equality."
  side="above" if a>h else "below"
  return "The entire interval is "+side+" "+fmt(h)+". The data support a population value "+side+" this claim at the stated confidence level."
