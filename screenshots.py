import os,sys,html,subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
def capture(keys):
 output=subprocess.run([sys.executable,'evo/APSTATS.py'],input='\n'.join(keys+['a']*7)+'\n',capture_output=True,encoding="utf8",env=dict(os.environ,PYTHONUTF8="1"),check=True).stdout
 return [p.strip() for p in output.split('\n\n\n\n') if p.strip()]
def frame(keys,i):
 return capture(keys)[i]
test=capture(['s','s','','','s','','100','55','.5','s','','.05','','','','',''])
pairs={
 'home':frame([],0),
 'topics':frame(['s','s','','s','s',''],6),
 'help':frame(['s','s','','','s','h'],6),
 'work':next(p for p in test if 'z=(0.55' in p),
 'test':next(p for p in test if 'p > \u03b1' in p),
 'frq':frame(['s']*5+['']+['s']*16+[''],23),
 'formula':frame(['s']*6+['','s','s',''],10),
 'plot':frame(['s']*4+['','']+['s']*5+['','1,2,3,4,5,6,7','2,4,5,4,7,9,10'],14)
}
out=Path('screens')
out.mkdir(exist_ok=True)
with sync_playwright() as p:
 exe=next((Path(os.environ['LOCALAPPDATA'])/'ms-playwright').glob('chromium_headless_shell-*/**/chrome-headless-shell.exe'))
 b=p.chromium.launch(executable_path=str(exe),headless=True)
 page=b.new_page(viewport={'width':352,'height':260},device_scale_factor=2)
 for name,c in pairs.items():
  print(name,ascii(c))
  assert len(c.splitlines())<=7 and max(map(len,c.splitlines()))<=24
  lines=[]
  rows=c.splitlines()
  if c.endswith("2nd Help"):rows=rows[:1]+[""]+rows[1:-1]+[""]+rows[-1:]
  for row in rows:
   selected=row.startswith(">") and not (c.endswith("> Done") or c.endswith("> Next"))
   if selected:row=" "+row[1:].lstrip()

   lines.append('<div class="'+('selected' if selected else '')+'">'+html.escape(row)+'</div>')
  page.set_content('<style>body{margin:0;background:white;color:black}div{white-space:pre;height:24px;padding-left:5px;font:600 18px/24px Consolas,monospace}.selected{color:white;background:#0668ee}</style>'+''.join(lines))
  page.screenshot(path=str(out/(name+'.png')))
 b.close()


