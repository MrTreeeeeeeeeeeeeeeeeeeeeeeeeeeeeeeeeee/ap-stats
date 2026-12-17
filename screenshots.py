import os,sys,html,subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
def capture(keys):
 output=subprocess.run([sys.executable,'evo/APSTATS.py'],input='\n'.join(keys+['0']*7)+'\n',capture_output=True,text=True,check=True).stdout
 return [p.rstrip() for p in output.split('\n\n\n\n') if p.strip()]
def frame(keys,i):
 return capture(keys)[i]
test=capture(['2','2','','','2','','100','55','.5','2','','.05','','',''])
pairs={
 'home':frame([],0),
 'topics':frame(['2','2','','2','2',''],6),
 'help':frame(['2','2','','','2','4'],6),
 'work':next(p for p in test if 'z=(0.55' in p),
 'test':next(p for p in test if '0.1586553' in p),
 'frq':frame(['6','','6','6','6','2',''],7),
 'formula':frame(['6','2','','2','2',''],6),
 'plot':frame(['2']*4+['','','6','','1,2,3,4,5,6,7','2,4,5,4,7,9,10'],10)
}
out=Path('screens')
out.mkdir(exist_ok=True)
with sync_playwright() as p:
 exe=next((Path(os.environ['LOCALAPPDATA'])/'ms-playwright').glob('chromium_headless_shell-*/**/chrome-headless-shell.exe'))
 b=p.chromium.launch(executable_path=str(exe),headless=True)
 page=b.new_page(viewport={'width':352,'height':260},device_scale_factor=2)
 for name,c in pairs.items():
  print(name,repr(c))
  assert len(c.splitlines())<=9 and max(map(len,c.splitlines()))<=24
  page.set_content('<style>body{margin:0;padding:16px 18px;background:#101927;color:#f7fafc}pre{font:21px/25px Consolas,monospace;margin:0}</style><pre>'+html.escape(c)+'</pre>')
  page.screenshot(path=str(out/(name+'.png')))
 b.close()

