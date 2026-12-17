try:
 from ti_system import disp_clr,wait_key
except ImportError:
 wait_key=None

keys=[]
def clear():
 if wait_key:
  try:
   disp_clr()
   return
  except Exception:pass
 print("\n"*3)

def setup():
 if not wait_key:return
 clear()
 print("AP STATS  /  2026-27")
 print("1 Set up arrow keys")
 print("2 Number menus")
 if input("Mode? ")!="1":return
 for s in ["Up","Down","Enter","Left","Help (choose a key)"]:
  print("Press "+s)
  try:k=wait_key()
  except Exception:
   del keys[:]
   return
  if k in keys:
   del keys[:]
   print("Using number menus")
   return
  keys.append(k)

def key():
 if keys:
  while True:
   try:k=wait_key()
   except Exception:
    del keys[:]
    break
   if k in keys:return "82e04"[keys.index(k)]
 return input("> ").strip() or "e"

def wrap(s):
 lines=[]
 for p in s.split("\n"):
  while len(p)>24:
   n=p[:25].rfind(" ")
   if n<=0:n=24
   lines.append(p[:n])
   p=p[n:].lstrip()
  lines.append(p)
 return lines

def show(title,s):
 lines=wrap(s)
 i=0
 while True:
  clear()
  print(title[:24])
  for line in lines[i:i+6]:print(line)
  last=i+6>=len(lines)
  if keys:print("Up/Dn  Enter next  <Back" if not last else "Up prev   Enter done")
  else:print("8 Prev 0 Back ENT Next" if not last else "8 Prev  Enter done")
  k=key()
  if k=="0":return
  if k=="8":i=max(0,i-6)
  if k in ("2","e"):
   if last:return
   i+=6

def menu(title,items,helptext=None,i=0):
 while True:
  clear()
  print(title[:17]+" "+str(i+1)+"/"+str(len(items)))
  j=i//5*5
  for t in range(j,min(j+5,len(items))):
   mark=" "
   if i==t:mark=">"
   print(mark+items[t][:23])
  if keys:print("Up/Dn Enter <Back Help")
  else:print("8^ 2v 6Pg 4Help 0Back")
  k=key()
  if k=="0":return -1
  if k=="e":return i
  if k=="8":i=(i-1)%len(items)
  if k=="2":i=(i+1)%len(items)
  if k=="6":i=(j+5)%len(items) if j+5<len(items) else 0
  if k=="4":
   if helptext:show(items[i],helptext[i])
   else:show(items[i],"Select "+items[i]+" to use this option. Enter confirms. Back cancels.")

class Cancel(Exception):
 pass

def choose(title,items,h=None):
 if not h:
  helpmap={
  "Summary n,mean,s":"Enter n, the sample mean and sample standard deviation, in that order.",
  "Raw data":"Enter each observation separated by commas. The program computes the mean and sample SD.",
  "Summary of D":"Enter n pairs, mean difference and sample SD of differences.",
  "Differences":"Enter one signed difference for each pair, always in the same order.",
  "Two paired lists":"Match the order in both lists. The program subtracts second from first.",
  "P(A and B)":"The chance that both events occur.",
  "P(A given B)":"Among outcomes in B, the fraction that also belong to A.",
  "Independent":"Knowing B occurred does not change the chance of A. Multiply probabilities.",
  "Disjoint":"The events cannot both happen. Their intersection has probability zero.",
  "P(A or B)":"Probability of A, B or both. Count the overlap only once.",
  "Center and SD":"Show the sampling distribution without finding a tail.",
  "Normal area too":"Find a cutoff or tail area using the normal approximation.",
  "Show results":"Show exact and cumulative binomial probabilities.",
  "Add range k to h":"Include both k and h in the probability.",
  "x to z":"Measure distance from the mean in SDs.",
  "z to x":"Convert a standardized position to original units.",
  "p < null":"Left tail. Detect a smaller true proportion.",
  "p > null":"Right tail. Detect a larger true proportion.",
  "p != null":"Split alpha equally between the tails."}
  h=[helpmap.get(x,x) for x in items]
 i=menu(title,items,h)
 if i<0:raise Cancel()
 return i

def ask(label,kind="",hint=""):
 tips={"n":"Positive whole number","c":"Count, 0 or more","p":"Probability, 0 to 1","a":"Decimal between 0 and 1","s":"Must be positive","v":"Numbers with commas","":"Enter a number"}
 while True:
  clear()
  print(label)
  print(tips[kind])
  print("Blank back, ? help")
  if hint:
   for line in wrap(hint)[:3]:print(line)
  s=input("> ").strip()
  if not s:raise Cancel()
  if s=="?":
   show(label,hint or tips[kind]+". "+label)
   continue
  try:
   if kind=="v" and s.upper() in ("L1","L2","L3","L4","L5","L6"):
    try:
     from ti_system import recall_list
     values=list(recall_list(int(s[1])))
    except Exception:
     show("List unavailable","Type the values separated by commas.")
     continue
   else:values=[float(t) for t in s.replace(","," ").split()]
   if not values or max([abs(t) for t in values])>=1e30 or any([t!=t for t in values]):continue
   if kind=="v":return values
   if len(values)!=1:continue
   x=values[0]
   if kind in ("n","c"):
    if int(x)!=x or x<0 or (kind=="n" and x==0):continue
    return int(x)
   if kind=="p" and not 0<=x<=1:continue
   if kind=="a" and not 0<x<1:continue
   if kind=="s" and x<=0:continue
   return x
  except (ValueError,OverflowError):pass

def vec(name):
 return ask(name,"v","Commas or L1 to L6 on TI. Keep pairs aligned.")

def fmt(x):
 return "{:.7g}".format(x)

def row(name,x):
 return name+" = "+fmt(x)+"\n"

def seq(x):
 return ", ".join([fmt(t) for t in x])

def check(ok,msg):
 if not ok:raise ValueError(msg)
