"""Replay all menus with the native MicroPython 1.13 Windows build."""
import os,subprocess,sys,tempfile,zipfile
from pathlib import Path
from navigation import build_routes
sequences,_=build_routes()
runner="""import builtins,gc
import APRUN
from APMATH import randtools
assert APRUN.diagnostic().startswith('PASS')
u,k=randtools()
for i in range(500):
 assert 0<=u()<1 and 1<=k(1,17)<=17
def display(*args):
 if args and args[0] in ['Missing module','Memory','Check inputs','List unavailable']:
  raise ValueError(args[0])
printer=print
builtins.print=display
count=0
low=gc.mem_free()
with open('inputs.txt') as f:
 for line in f:
  keys=iter(line.rstrip('\\r\\n').split('|'))
  builtins.input=lambda prompt:next(keys)
  APRUN.start()
  count+=1
  gc.collect()
  low=min(low,gc.mem_free())
printer(count,'paths passed. Minimum free bytes after collection',low)
"""
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp)
 with zipfile.ZipFile('APSTATS-Evo.zip') as z:
  assert z.testzip() is None
  z.extractall(root)
  assert all(Path(p).read_bytes()==z.read(p) for p in z.namelist())
 (root/'inputs.txt').write_text(''.join('|'.join(x)+'\n' for x in sequences),encoding='ascii')
 (root/'stress.py').write_text(runner,encoding='ascii')
 env=dict(os.environ,MICROPYPATH='.;evo')
 subprocess.run([sys.argv[1],'-X','heapsize=190K','stress.py'],cwd=root,env=env,check=True)
