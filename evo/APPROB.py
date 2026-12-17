from APUI import *
from APMATH import *

def area(mu,s,df=0):
 check(s>0,"Need positive SD")
 i=choose("Find area",["Left of x","Right of x","Between bounds","Outside bounds","Inverse left area"],["P(X <= x)","P(X >= x)","P(low < X < high)","Both tails beyond bounds","Enter the fraction below the desired cutoff."])
 if i==4:
  p=ask("Left area","a")
  z=inv(p,df)
  if df:return row("t*",z)
  return row("Std cutoff",z)+row("mu+cutoff*SD",mu+z*s)
 a=ask("x" if i<2 else "Lower bound")
 x=(a-mu)/s
 t=row("t",x) if df else row("(x-mu)/SD",x)
 if i==0:p=sf(-x,df)
 elif i==1:p=sf(x,df)
 else:
  b=ask("Upper bound")
  check(b>=a,"Reversed limits")
  y=(b-mu)/s
  t+=row("Upper t" if df else "Upper std",y)
  if i==3:p=sf(-x,df)+sf(y,df)
  elif x>=0:p=sf(x,df)-sf(y,df)
  else:p=sf(-y,df)-sf(-x,df)
 return t+row("Probability",p)+"About "+fmt(100*p)+"% fall in this region under the model."

def sample(i):
 m=v=0
 t="Check random selection and N>=10n without replacement.\n"
 for j in range(1+i%2):
  n=ask("Sample n"+str(j+1),"n")
  if i<2:
   u=ask("Population p","p")
   a=u*(1-u)
   t+=row("np",n*u)+row("n(1-p)",n*(1-u))
   if min(n*u,n*(1-u))<10-1e-10:t+="STOP normal approximation. Small expected count.\n"
  else:
   u=ask("Population mean")
   a=ask("Population SD","s")**2
   if n<30:t+="Small n. Check normal population.\n"
  m+=(-1)**j*u
  v+=a/n
 if i%2:t+="Independent groups, 1 minus 2. Add variances.\n"
 t+=row("Center",m)+row("SD=sqrt(sum var/n)",sqrt(v))
 if not v or "STOP" in t:return t
 if choose("Results",["Center and SD","Normal area too"]):t+=area(m,sqrt(v))
 return t

def prob(i):
 if i==0:return area(ask("Mean"),ask("SD","s"))
 if i==1:
  n=ask("Trials n","n")
  p=ask("Success p","p")
  k=ask("Successes k","c")
  check(k<=n,"k cannot exceed n")
  a,b,c=binom(n,p,k)
  s="Independent binary trials, constant p.\n"+row("n",n)+row("p",p)+row("np",n*p)+row("sqrt(np(1-p))",sqrt(n*p*(1-p)))+"k="+str(k)+"\n"+row("P(X=k)",a)+row("P(X<=k)",b)+row("P(X>=k)",c)
  s+=row("P(X<k)",binom(n,p,k-1)[1] if k else 0)+row("P(X>k)",binom(n,p,k+1)[2] if k<n else 0)
  if choose("Binomial",["Show results","Add range k to h"]):
   h=ask("Upper h","c")
   check(k<=h<=n,"Need k<=h<=n")
   d,e,f=binom(n,p,h)
   s+=row("P(k<=X<=h)",a if h==k else (c-f+d if c<.5 else e-b+a))
  return s
 if i==2:
  x=vec("Outcomes")
  p=vec("Probabilities")
  check(len(p)==len(x) and min(p)>=0 and abs(sum(p)-1)<1e-7,"Match lists. Need nonnegative p totaling 1.")
  m=sum([a*b for a,b in zip(x,p)])
  v=sum([(a-m)**2*b for a,b in zip(x,p)])
  return row("E(X)=sum x*p",m)+row("Var=sum (x-m)^2*p",v)+row("SD=sqrt(Var)",sqrt(v))+"Over many repetitions expect an average near "+fmt(m)+"."
 if i==3:
  a=ask("P(A)","p")
  b=ask("P(B)","p")
  j=choose("Given",["P(A and B)","P(A given B)","Independent","Disjoint","P(A or B)"])
  if j==0:c=ask("Intersection","p")
  if j==1:
   check(b>0,"Given event has P=0")
   c=b*ask("P(A given B)","p")
  if j==2:c=a*b
  if j==3:c=0
  if j==4:c=a+b-ask("Union","p")
  lo=max(0,a+b-1)
  hi=min(a,b)
  check(lo-1e-12<=c<=hi+1e-12,"Impossible overlap")
  c=min(hi,max(lo,c))
  u=min(1,max(0,a+b-c))
  s=row("Both",c)+row("A or B=A+B-both",u)+row("Neither",max(0,1-u))+row("Only A",max(0,a-c))+row("Only B",max(0,b-c))+row("P(A)*P(B)",a*b)
  if b:s+=row("P(A|B)=both/B",c/b)
  if a:s+=row("P(B|A)=both/A",c/a)
  return s+"Independent if product equals both."
 if i==4:
  a=ask("P(A)","p")
  b=ask("P(B given A)","p")
  c=ask("P(B given not A)","p")
  d=a*b+(1-a)*c
  s=row("P(A and B)",a*b)+row("P(not A and B)",(1-a)*c)+row("P(B)=sum paths",d)
  if d:s+=row("P(A|B)=ab/P(B)",a*b/d)
  return s
 if i==5:
  random,randint=randtools()
  n=ask("Trials per run","n")
  p=ask("Success p","p")
  k=ask("At least k","c")
  r=ask("Runs","n")
  check(n*r<=200000 and k<=n,"k<=n, <=200000 draws")
  hits=0
  for j in range(r):
   count=0
   for t in range(n):
    if random()<p:count+=1
   if count>=k:hits+=1
  return "Draw "+str(n)+" independent uniforms per run. Count draws below "+fmt(p)+".\n"+row("Runs with >=k",hits)+row("Estimated P",hits/r)+row("Exact P",binom(n,p,k)[2])
 if i==6:return area(0,1,ask("Degrees freedom","s"))
 if i==7:
  x=ask("Chi-square")
  check(x>=0,"Need x>=0")
  return row("P(chi^2 >= x)",chi(x,ask("df","n")))
 if i==8:
  p=ask("Success p","p")
  n=ask("Independent tries","n")
  return row("None=(1-p)^n",(1-p)**n)+row("At least one",1-(1-p)**n)
 if i==9:
  n=ask("Total choices","n")
  k=ask("How many picked","c")
  check(k<=n and n<=150,"0<=k<=n<=150")
  c=1
  for v in range(min(k,n-k)):c=c*(n-v)//(v+1)
  return row("n choose k",c)+"Order ignored, no repeats."
 if i==10:
  m=ask("Mean")
  s=ask("SD","s")
  if choose("Convert",["x to z","z to x"]):
   z=ask("z")
   return "x=mu+z*sigma\n"+fmt(m)+"+("+fmt(z)+")*"+fmt(s)+"\n"+row("x (raw score)",m+s*z)
  x=ask("x")
  return "z=(x-mu)/sigma\n("+fmt(x)+"-("+fmt(m)+"))/"+fmt(s)+"\n"+row("z (standard score)",(x-m)/s)
 if i==11:
  x=ask("Known x")
  p=ask("Area left of x","a")
  z=inv(p)
  if choose("Unknown",["Find mean","Find SD"],["Use the known SD and percentile.","Use the known mean and percentile."]):
   check(abs(z)>1e-10,"Median cannot fix SD")
   s=(x-ask("Known mean"))/z
   check(s>0,"Check side of mean")
   return row("z",z)+row("SD=(x-mean)/z",s)
  return row("z",z)+row("mean=x-z*SD",x-z*ask("Known SD","s"))
 if i==12:
  x=vec("Outcomes")
  p=vec("Probabilities")
  check(len(x)==len(p) and min(p)>=0 and abs(sum(p)-1)<1e-7,"Check distribution")
  a=ask("Lower a")
  b=ask("Upper b")
  check(a<=b,"Reversed limits")
  return "Sum probabilities for included outcomes.\n"+row("P(X<=a)",sum([w for v,w in zip(x,p) if v<=a]))+row("P(a<=X<=b)",sum([w for v,w in zip(x,p) if a<=v<=b]))+row("P(X>=b)",sum([w for v,w in zip(x,p) if v>=b]))
