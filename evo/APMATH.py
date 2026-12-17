from math import sqrt,log,exp,ceil

# Minimal MicroPython builds expose only getrandbits.
def randtools():
 try:
  from random import random,randint
  return random,randint
 except ImportError:
  try:
   from random import getrandbits
  except ImportError:
   try:
    from urandom import getrandbits
   except ImportError:
    raise ValueError("Random module unavailable")
 def unit():
  return getrandbits(30)/1073741824
 def integer(a,b):
  width=b-a+1
  if width>1073741824:raise ValueError("Range too large")
  limit=1073741824//width*width
  while True:
   v=getrandbits(30)
   if v<limit:return a+v%width
 return unit,integer

def lg(x):
 a=0.99999999999981
 for i,c in enumerate((676.5203681218851,-1259.139216722403,771.3234287776531,-176.6150291621406,12.50734327868691,-.13857109526572,9.984369578e-6,1.505632735e-7)):
  a+=c/(x+i)
 t=x+6.5
 return .91893853320467+(x-.5)*log(t)-t+log(a)

def safe(x):
 if abs(x)<1e-30:return 1e-30
 return x

def beta(a,b,x):
 if x<=0:return 0.
 if x>=1:return 1.
 flip=x>(a+1)/(a+b+2)
 if flip:a,b,x=b,a,1-x
 c=1.
 d=1/safe(1-(a+b)*x/(a+1))
 h=d
 for m in range(1,501):
  v=a+2*m
  for k in (m*(b-m)*x/((v-1)*v),-(a+m)*(a+b+m)*x/(v*(v+1))):
   d=1/safe(1+k*d)
   c=safe(1+k/c)
   h*=d*c
  if abs(c*d-1)<1e-12:break
 else:raise ValueError("Beta convergence")
 h*=exp(lg(a+b)-lg(a)-lg(b)+a*log(x)+b*log(1-x))/a
 if flip:return 1-h
 return h

def chi(v,df):
 if v<=0:return 1.
 x=v/2
 a=df/2
 w=exp(a*log(x)-x-lg(a))
 if x<a+1:
  h=d=1/a
  for i in range(1,1001):
   d*=x/(a+i)
   h+=d
   if d<h*1e-13:return max(0.,1-w*h)
 else:
  b=x+1-a
  c=1e30
  h=d=1/b
  for i in range(1,1001):
   k=i*(a-i)
   b+=2
   d=1/safe(b+k*d)
   c=safe(b+k/c)
   h*=c*d
   if abs(c*d-1)<1e-12:return w*h
 raise ValueError("Gamma convergence")

def sf(z,df=0):
 if df:p=beta(df/2,.5,df/(df+z*z))/2
 else:p=chi(z*z,1)/2
 if z<0:return 1-p
 return p

def inv(p,df=0):
 if p<=0 or p>=1:raise ValueError("Need 0 < area < 1")
 if p==.5:return 0.
 a=0.
 b=1.
 q=min(p,1-p)
 while sf(b,df)>q:
  b*=2
  if b>1e10:raise ValueError("Extreme tail")
 for i in range(45):
  m=(a+b)/2
  if sf(m,df)>q:a=m
  else:b=m
 if p<.5:return -m
 return m

def binom(n,p,k):
 if p==0 or p==1:
  x=n*p
  return (int(k==x),int(k>=x),int(k<=x))
 mass=exp(lg(n+1)-lg(k+1)-lg(n-k+1)+k*log(p)+(n-k)*log(1-p))
 lo=hi=1.
 if k<n:lo=beta(n-k,k+1,1-p)
 if k>0:hi=beta(k,n-k+1,p)
 return mass,lo,hi

def avg(x):
 return sum(x)/len(x)

def sd(x):
 m=avg(x)
 return sqrt(sum([(v-m)**2 for v in x])/(len(x)-1))

def med(x):
 n=len(x)
 return (x[n//2]+x[(n-1)//2])/2

def quart(x):
 y=sorted(x)
 n=len(y)//2
 return med(y[:n]),med(y),med(y[-n:])

def fit(x,y):
 u=avg(x)
 v=avg(y)
 r=sum([(i-u)*(j-v) for i,j in zip(x,y)])/((len(x)-1)*sd(x)*sd(y))
 b=r*sd(y)/sd(x)
 return v-b*u,b,r

def welch(a,n,b,m):
 x=a*a/n
 y=b*b/m
 return sqrt(x+y),(x+y)**2/(x*x/(n-1)+y*y/(m-1))
