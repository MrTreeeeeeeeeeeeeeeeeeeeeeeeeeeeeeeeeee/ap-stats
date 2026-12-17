cases={'G3':'1,2,3,4,5,70','G4':'13,16,24,31','P11':'12 .75 1 10','P12':'1,2,3 .1,.2,.7 2 3','X7':'1 3 0',
'D0':'1,2,3,4,5,70','D1':'2,3,5 3,4,5','D2':'1,2,2,3 2','D3':'5 2 4 -3','D4':'3,4,8','D5':'1,2,3,4 0 2','D6':'50 5','D7':'1,2,3 3,4,5',
'G0':'1,2,2,3','G1':'1,2,3,4 1,3,9,12','G2':'1,2,3,4 1,3,9,12',
'P0':'10 2 2 8 12','P1':'10 .3 3 1 5','P2':'1,2,3 .25,.25,.5','P3':'.4 .6 0 .2','P4':'.4 .8 .1','P5':'5 .3 3 100','P6':'9 4 .975','P7':'2.5 3','P8':'.1 5','P9':'10 3','P10':'100 15 0 130',
'R0':'1,2,3,4 1,3,9,12','R1':'3 5 .8 3 2','R2':'1 2 5','R3':'1 2 5 12',
'X0':'1 3','X1':'.8','X2':'1 5 2 3','X3':'.5 .6 100 .05 2','X4':'1,2,3 3,4,5 50','X5':'-.8','X6':'4 1,2,3 3',
'C0':'2 20,30 40,10','C1':'2 20,30 40,10 0 .05',
'S0':'100 .3 1 0 .4','S1':'100 .3 120 .4 0','S2':'50 30 4 0','S3':'50 30 4 40 32 6 0',
'N0':'.95 1 5','N1':'.95 .05 .5',
'I0':'100 55 .95','I1':'100 55 .5 1 .05','I2':'100 55 120 75 .95','I3':'100 55 120 75 2 .05',
'I4':'0 20 12 3 .95','I5':'0 20 12 3 10 2 .05','I6':'2 1,4,6,7 2,3,4,5 .95','I7':'1 1,2,3,4 0 1 .05',
'I8':'0 22 15 3 0 40 14 4 .95','I9':'0 22 15 3 0 40 14 4 0 .05'}
def execute(code,values):
 import APUI,APRUN
 q=values.split()
 def ask(label,kind="",hint=""):
  x=q.pop(0)
  if kind=="v":return [float(t) for t in x.split(",")]
  if kind in ("n","c"):return int(x)
  return float(x)
 def choose(*args):return int(q.pop(0))
 import APDATA,APINF,APPROB,APEXTRA
 mods=[APUI,APDATA,APINF,APPROB,APEXTRA]
 previous=[(m.ask,m.choose) for m in mods]
 for mod in mods:
  mod.ask=ask
  mod.choose=choose
 try:result=APRUN.run(code)
 finally:
  for mod,old in zip(mods,previous):
   mod.ask,mod.choose=old
 assert result and not q,code
 return result


