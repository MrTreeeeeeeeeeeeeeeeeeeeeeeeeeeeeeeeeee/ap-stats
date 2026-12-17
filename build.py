from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from collections import defaultdict
root=Path(__file__).resolve().parent
dest=root/'evo'
groups=defaultdict(list)
tools=[[] for _ in range(5)]
for name in ['cards','extra','formulas','tools']:
 for line in (root/(name+'.txt')).read_text('ascii').splitlines():
  if not line: continue
  parts=line.split('|')
  if name=='tools':
   g,code,title,body=parts
   tools[int(g)-1].append((title,body,code))
  else:
   g,title,body=parts
   groups[g].append((title,body))
  assert len(title)<=23 and body,(g,title)
def render(row):
 # Short adjacent string literals keep long cards editable.
 s='('+repr(row[0])+',\n'
 body=row[1]
 while body:
  s+=repr(body[:75])+'\n'
  body=body[75:]
 if len(row)>2:s+=','+repr(row[2])
 return s+'),\n'
for key,mod in zip('12345TSM','ONE TWO THREE FOUR FIVE WRITE SHEET STUDY'.split()):
 (dest/('AP'+mod+'.py')).write_text('cards=[\n'+''.join(map(render,groups[key]))+']\n',encoding='ascii',newline='\n')
(dest/'APTOOLS.py').write_text('tools=[\n'+''.join('[\n'+''.join(map(render,unit))+'],\n' for unit in tools)+']\n',encoding='ascii',newline='\n')
topics=[[] for _ in tools]
coverage=['# Topic index for 2026-27','','Open a unit and select **By course topic**. The numbers follow the Fall 2026 AP Statistics course guide.','','| Topic | Reading | Calculators |','|---|---|---|']
for line in (root/'topics.txt').read_text().splitlines():
 num,title,ids,codes=line.split('|')
 g=int(num.split('.')[0])-1
 name=num+' '+title
 assert len(name)<=23 and num==str(g+1)+'.'+str(len(topics[g])+1),name
 ids=[int(i) for i in ids.split()]
 codes=[] if codes=='-' else codes.split()
 labels={t[2]:t[0] for t in tools[g]}
 coverage.append('| '+name+' | '+', '.join(groups[str(g+1)][i][0] for i in ids)+' | '+', '.join(labels[c] for c in codes)+' |')
 topics[g].append((name,ids,codes))
assert list(map(len,topics))==[13,12,15,10,5]
(root/'Coverage.md').write_text('\n'.join(coverage)+'\n',encoding='ascii')
(dest/'APINDEX.py').write_text('topics=[\n'+''.join('[\n'+''.join(repr(row)+',\n' for row in group)+'],\n' for group in topics)+']\n',encoding='ascii')
print('Cards' , {k:len(v) for k,v in groups.items()},'Tools',list(map(len,tools)))
with ZipFile(root/'APSTATS-Evo.zip','w',ZIP_DEFLATED) as z:
 for p in sorted(dest.glob('*.py')):
  compile(p.read_text('ascii'),p.name,'exec')
  assert len(p.stem)<=8 and p.stat().st_size<16000
  z.write(p,'evo/'+p.name)
 for f in ['README.md','Try-APStats.cmd','Coverage.md']+[p.relative_to(root).as_posix() for p in (root/'screens').glob('*.png')]:
  if (root/f).exists():z.write(root/f,f)

