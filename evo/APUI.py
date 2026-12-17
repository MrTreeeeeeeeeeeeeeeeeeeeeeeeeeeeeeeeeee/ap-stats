try:
 from ti_system import disp_clr,wait_key
except ImportError:
 wait_key=None

try:
 from ti_system import disp_at
except ImportError:
 disp_at=None

previous=None
color=True
menu_hint="< Back  > Open  2nd Help"

def clear():
 global previous
 previous=None
 if wait_key:
  try:
   disp_clr()
   return
  except Exception:pass
 print("\n"*3)

def screen(rows,reading=False):
 global previous,color,disp_at
 original=rows
 if disp_at:
  try:
   # Native text positions are whole rows. Keep the choices stationary.
   if rows and rows[-1]==menu_hint:
    rows=rows[:1]+[""]+rows[1:-1]+[""]+rows[-1:]
   if previous is None:
    disp_clr()
    previous=[]
   for j in range(max(len(previous),len(rows))):
    line=rows[j] if j<len(rows) else ""
    if j<len(previous) and line==previous[j]:continue
    # Only menu and entry rows use a selection marker.
    selected=not reading and line.startswith(">")
    if color:
     try:
      if selected:
       label=" "+line[1:].lstrip()
       disp_at(j+1,label+" "*(31-len(label)),"left",7,4)
      else:
       label=line
       disp_at(j+1,label or " ","left",0,7)
      continue
     except (TypeError,ValueError):
      color=False
      previous=None
      return screen(original,reading)
    disp_at(j+1,line or " ","left")
   previous=rows
   return
  except Exception:
   disp_at=None
 clear()
 for line in original:print(line)

def key():
 while wait_key:
  k=wait_key()
  if k==25:return "w"
  if k==34:return "s"
  if k==24 or k==45:return "a"
  if k==26 or k==105:return "d"
  if k==21:return "h"
 # Desktop terminal only
 return input("").strip().lower() or "d"

try:
 symbols=(chr(956),chr(963),chr(945),chr(946),chr(967)+"^2")
 greek=True
except (ValueError,OverflowError):
 symbols=None
 greek=False

def notation(s):
 # Expand only whole math tokens, keeping words such as "must" intact.
 if "mu" not in s and "sigma" not in s and "alpha" not in s and "beta" not in s and "chi^2" not in s:return s
 if greek:
  replacements=symbols
 else:
  replacements=("mean","SD","sig level","Type II risk","chi-square")
 for term,value in zip(("mu","sigma","alpha","beta","chi^2"),replacements):
  if term not in s:continue
  start=0
  while True:
   i=s.find(term,start)
   if i<0:break
   end=i+len(term)
   start=end
   if i and s[i-1].isalpha():continue
   if end<len(s) and s[end].isalpha() and s[end]!="D":continue
   s=s[:i]+value+s[end:]
   start=i+len(value)
 return s

def symbol_menu():
 global greek
 if not symbols:
  show("Plain text","Greek unavailable. Mean and SD will be used.")
  return
 choice=menu("Math notation",["Use words","Use Greek letters"],
  ["Mean and standard deviation. SD in equations.","Greek symbols are the default. Changes last until exit."],
  int(greek),[["Mean  SD  sig level"],["   ".join(symbols)]])
 if choice>=0:greek=choice==1

def wrap(s):
 s=notation(s)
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
 pages=(len(lines)+4)//5
 i=0
 while True:
  last=i+5>=len(lines)
  pos=" "+str(i//5+1)+"/"+str(pages) if pages>1 else ""
  head=notation(title)[:24-len(pos)]+pos
  footer=("Up prev  " if i else "")+"< Back  > "+("Done" if last else "Next")
  screen([head]+lines[i:i+5]+[footer],True)
  k=key()
  if k=="a" or (k=="d" and last):return
  if k=="w":i=max(0,i-5)
  if k in ("s","d") and not last:i+=5

def menu(title,items,helptext=None,i=0,notes=None):
 # The Evo has a shallow Python stack. Avoid nested comprehension frames.
 labels=[]
 for item in items:labels.append(notation(item))
 items=labels
 if notes:
  converted=[]
  for group in notes:
   lines=[]
   for line in group:lines.append(notation(line))
   converted.append(lines)
  notes=converted
 if type(title)==list:
  headings=[]
  for t in title:headings.append(notation(t))
  title=headings
 else:title=notation(title)
 while True:
  heading=title[i] if type(title)==list else title
  pos=" "+str(i//5+1)+"/"+str((len(items)+4)//5) if len(items)>5 else ""
  rows=[heading[:24-len(pos)]+pos]
  if notes:rows+=notes[i]
  j=i//5*5
  for t in range(j,min(j+5,len(items))):
   rows.append((">" if i==t else " ")+items[t][:23])
  screen(rows+[menu_hint])
  k=key()
  if k=="a":return -1
  if k=="d":return i
  if k=="w":i=(i-1)%len(items)
  if k=="s":i=(i+1)%len(items)
  if k=="h":
   if helptext:show(items[i],helptext[i])
   else:show(items[i],"Select "+items[i]+" to use this option. Right confirms. Left cancels.")

class Cancel(Exception):
 pass

class Previous(Exception):
 pass

history=[]
step=0
tool=""
active=""

def solve(fn,code,title):
 global step,tool,active
 active=code
 tool=title
 try:
  while True:
   step=0
   try:return fn(code)
   except Previous:
    if step==0:raise Cancel()
    del history[step:]
   except (ValueError,ZeroDivisionError,OverflowError) as e:
    if not history:raise
    del history[step:]
    show("Check inputs",str(e)+"\nEdit the last entry or press Left to revise earlier ones.")
 finally:
  del history[:]
  step=0
  tool=""
  active=""

def record(value,raw):
 global step
 if tool:
  history.append((value,raw))
  step+=1
 return value

def choose(title,items,h=None):
 global step
 if step+1<len(history):
  step+=1
  return history[step-1][0]
 old=history.pop()[0] if step<len(history) else 0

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
 notes=None
 if title=="Convert":
  title="What to find?"
  items=["Find z from x","Find x from z"]
  notes=[[eq,"x = raw score","z = standard score"] for eq in ("z=(x-mu)/sigma","x=mu+z*sigma")]
 elif title=="Find area":
  v,u=("T","t") if active=="P6" else ("X","x")
  title=["P("+v+" <= "+u+")","P("+v+" >= "+u+")","P(low<"+v+"<high)","1-P(low<"+v+"<high)","Given P("+v+" <= "+u+")"]
  items=["Below cutoff","Above cutoff","Between cutoffs","Outside cutoffs","Cutoff from area"]
  h=["P("+v+" <= "+u+"), "+u+" = cutoff","P("+v+" >= "+u+"), "+u+" = cutoff","P(low <= "+v+" <= high)","1-P(low <= "+v+" <= high)",h[4]]
 elif title=="Unknown":
  items=["Find mean","Find standard deviation"]
  notes=[["mu=x-z*sigma"],["sigma=(x-mu)/z"]]
 elif title=="Given":
  title=["P(A and B)","P(A|B)","P(both)=P(A)*P(B)","P(both)=0","P(A or B)"]
  items=["Both events","A given B","Independent events","Cannot overlap","Either or both"]
 elif title=="Alternative":
  title="Claim direction"
  items=["Lower","Higher","Different"]
  target={"I1":"p","I3":"p1-p2","I5":"mu","I7":"muD","I9":"mu1-mu2","X3":"p"}.get(active,"value")
  ref="0" if active in ("I3","I9") else ("p0" if active in ("I1","X3") else "mu0")
  notes=[["Ha: "+target+op+ref,"Ha = alternative claim"] for op in (" < "," > "," != ")]
 elif title.startswith("Input"):
  title="Given data"+title[5:]
  if len(items)==3:
   items=["Difference summary","Differences","Paired lists"]
   notes=[["d=first-second",v] for v in ("n, mean, SD","d = differences","Matched observations")]
  else:
   items=["Summary statistics","Raw observations"]
   notes=[["n = sample size","xbar = sample mean","s = sample SD"],["xbar=sum(x)/n","x = observations"]]
 elif title=="Chi-square":
  items=["Independence","Homogeneity"]
  notes=[["One sample","Two categorical traits"],["Multiple groups","One categorical trait"]]
 elif title=="Binomial":
  items=["Single cutoff","Inclusive range"]
  notes=[["P(X=k), tails","k = success count"],["P(k<=X<=h)","h = upper count"]]
 elif title=="Results":
  items=["Mean and SD","Add probability"]
  notes=[["SD = standard deviation"],["Normal approximation"]]
 i=menu(title,items,h,old,notes)
 if i<0:raise Previous()
 return record(i,None)

def parse(s,kind):
 if not s:raise ValueError("Enter a value")
 if kind=="v" and s.upper() in ("L1","L2","L3","L4","L5","L6"):
  try:
   from ti_system import recall_list
   values=list(recall_list(int(s[1])))
  except Exception:raise ValueError("List unavailable")
 else:
  if any([not x.strip() for x in s.split(",")]):raise ValueError("Missing list value")
  try:values=[float(t) for t in s.replace(","," ").split()]
  except (ValueError,OverflowError):raise ValueError("Check number format")
 if not values:raise ValueError("Empty list")
 for x in values:
  if abs(x)>=1e30 or x!=x:raise ValueError("Number out of range")
 if kind=="v":return values
 if len(values)!=1:raise ValueError("Use one number")
 x=values[0]
 if kind in ("n","c"):
  if int(x)!=x:raise ValueError("Whole numbers only")
  if x<0 or (kind=="n" and x==0):raise ValueError("Min 1" if kind=="n" else "Min 0")
  return int(x)
 if kind=="p" and not 0<=x<=1:raise ValueError("Use 0 to 1")
 if kind=="a" and not 0<x<1:raise ValueError("Use 0 < value < 1")
 if kind=="s" and x<=0:raise ValueError("Must be above 0")
 return x

def ask(label,kind="",hint=""):
 global step
 if step+1<len(history):
  step+=1
  return history[step-1][0]
 s=history.pop()[1] if step<len(history) else ""
 tips={"n":"Whole number, 1 or more","c":"Whole number, 0 or more","p":"0 to 1, e.g. 25% = .25","a":"0 < decimal < 1","s":"Positive number","v":"1,2,3 or Down for list","":"Number, e.g. -2.5"}
 from APRUN import field
 name,eq=field(active,label,history)
 eq=notation(eq)
 if not greek:
  plain={"Mean":"Mean","SD":"Standard deviation","Known mean":"Known mean","Known SD":"Known standard deviation","Planning SD":"Estimated SD","Population SD":"Population SD","Population mean":"Population mean","Alpha":"Significance level","Alpha e.g. .05":"Significance level","Mean X":"Mean of X","SD X":"SD of X","Mean Y":"Mean of Y","SD Y":"SD of Y"}
  if name.startswith("mu0 ="):name="Claimed mean"
  elif name.startswith("mu1 =") or name.startswith("mu2 ="):name="Population mean "+name[2]
  elif name.startswith("sigma1 =") or name.startswith("sigma2 ="):name="Population SD "+name[5]
  else:name=plain.get(label,name)
 name=notation(name)
 tip=tips[kind]
 if label.startswith("Confidence"):tip="95% confidence = .95"
 if label.startswith("Alpha"):tip="5% significance = .05"
 if label.startswith("Sample size"):tip="Total observations"
 if label.startswith("Successes"):tip="Count meeting the rule"
 if label=="Null value":tip="Claim under H0"
 if active=="P10":
  tip={"Mean":"Population average","SD":"Use population SD","x":"Original measurement","z":"SDs from mean"}.get(label,tip)
 if label=="Prior p or .5":tip="Unknown? Use .5"
 title=(str(step+1)+". "+notation(tool))[:24]
 error=""
 digits={102:"0",92:"1",93:"2",94:"3",82:"4",83:"5",84:"6",72:"7",73:"8",74:"9",103:".",104:"-",95:"-",62:","}
 while True:
  if wait_key:
   visible=s if len(s)<=20 else "..."+s[-17:]
   screen([title,eq or tip,name,"> "+visible+"_",error or tip,"DEL Erase CLR Reset","< Back  > OK  2nd Help"])
   k=wait_key()
   error=""
   if k==24:raise Previous()
   if k==45:s=""
   elif k==23:s=s[:-1] if not s.startswith("L") else ""
   elif k==21:
    lead=hint or tip
    parts=[x for x in (eq,lead,tips[kind] if lead!=tips[kind] else "") if x]
    show(name,"\n".join(parts)+"\nUse (-) for negatives. DEL erases one digit. CLEAR empties the field. Left edits the previous answer. ENTER accepts.")
   elif k==34 and kind=="v":
    i=menu("Read list",["L1","L2","L3","L4","L5","L6"])
    if i>=0:s="L"+str(i+1)
   elif k in digits:
    if s.startswith("L"):s=""
    c=digits[k]
    part=s.split(",")[-1]
    if c=="," and (kind!="v" or part in ("","-",".")):error="Check comma"
    elif c=="-" and part:error="Sign goes first"
    elif c=="." and "." in part:error="One decimal per value"
    else:s+=c
   elif k in (26,105):
    try:return record(parse(s,kind),s)
    except ValueError as e:error=str(e)[:24]
   else:error="2nd for input help"
  else:
   clear()
   print(title)
   print(eq)
   print(name)
   print(tip)
   if error:print(error)
   print("Blank back, ? help")
   s=input("> ").strip()
   if not s:raise Previous()
   if s=="?":
    show(name,hint or tip)
    continue
   try:return record(parse(s,kind),s)
   except ValueError as e:
    error=str(e)
    if error=="List unavailable":show(error,"Enter numbers with commas.")

def vec(name):
 return ask(name,"v","Commas or L1 to L6 on TI. Keep pairs aligned.")

def fmt(x):
 if type(x)==int and abs(x)<10**12:return str(x)
 return "{:.7g}".format(float(x))

def row(name,x):
 return name+" = "+fmt(x)+"\n"

def seq(x):
 return ", ".join([fmt(t) for t in x])

def check(ok,msg):
 if not ok:raise ValueError(msg)
