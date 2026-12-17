"""Run the unmodified ZIP modules in ARM MicroPython on Unicorn Cortex-M33."""
import os,struct,zipfile,sys
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'.arm-local'/'pylib'))
from unicorn import Uc,UC_ARCH_ARM,UC_MODE_THUMB,UC_MODE_MCLASS,UC_HOOK_MEM_WRITE,UC_HOOK_INTR,UC_PROT_READ
from unicorn.arm_const import UC_CPU_ARM_CORTEX_M33,UC_ARM_REG_PC,UC_ARM_REG_SP
from elftools.elf.elffile import ELFFile
fw=root/'.arm-local'/'firmware.elf'
if not fw.exists():fw=Path(os.environ['MPROOT'])/'ports/aparm/buildsj/firmware.elf'
interactive="""import builtins,uctypes
def readkey(prompt):
 print(chr(30))
 n=uctypes.bytes_at(0x200f0000,1)[0]
 return uctypes.bytes_at(0x200f0001,n).decode()
builtins.input=readkey
import APSTATS
"""
driver="""import builtins,sys,gc,uctypes
print(sys.implementation)
keys=iter(['s','s','','','s','','100','55','.5','s','','.05','','','','','a','a','a','a'])
builtins.input=lambda prompt:next(keys)
import APSTATS,APRUN
msg=APRUN.diagnostic()
print(msg)
assert msg.startswith('PASS')
import APUI
codes=iter([92,102,92,105,24,23,102,105,83,83,105,103,83,105,34,105,103,102,83,105])
APUI.wait_key=lambda:next(codes)
answer=APUI.solve(APRUN.run,'I1','1 prop z test')
assert '0.1586553' in answer
APUI.wait_key=None
print('ARM keypad replay passed')
printer=print
def display(*args):
 if args and args[0] in ('Missing module','Memory','Check inputs','List unavailable'):
  raise ValueError(args[0])
builtins.print=display
count=0
gc.collect()
low=gc.mem_free()
addr=0x200e0000
while True:
 size=uctypes.bytes_at(addr,1)[0]
 if not size:break
 line=uctypes.bytes_at(addr+1,size).decode()
 addr+=size+1
 keys=iter(line.split('|'))
 APRUN.start()
 count+=1
 gc.collect()
 low=min(low,gc.mem_free())
printer('ARM PASS',count,low)
"""
def run(driver,live=False,routes=None):
 cpu=Uc(UC_ARCH_ARM,UC_MODE_THUMB|UC_MODE_MCLASS)
 cpu.ctl_set_cpu_model(UC_CPU_ARM_CORTEX_M33)
 cpu.mem_map(0,4194304)
 with fw.open('rb') as f:
  for s in ELFFile(f).iter_segments():
   if s['p_type']=='PT_LOAD':cpu.mem_write(s['p_paddr'],s.data())
 cpu.mem_map(0x40004000,4096)
 cpu.mem_map(0x20000000,0xf0000,UC_PROT_READ)
 cpu.mem_map(0x200f0000,4096)
 with zipfile.ZipFile(root/'APSTATS-Evo.zip') as z:
  files={Path(p).name:z.read(p) for p in z.namelist() if p.startswith('evo/') and p.endswith('.py')}
 assert 'MIDTERM.py' in files and 'APSTATS.py' in files
 files['DRIVER.py']=driver.encode()
 if 'addr=0x200e0000' in driver:
  if routes is None:
   from navigation import build_routes
   sequences,_=build_routes()
  else:sequences=routes
  paths=['|'.join(seq).encode() for seq in sequences]
  cpu.mem_write(0x200e0000,b''.join(bytes([len(x)])+x for x in paths)+b'\0')
 cpu.mem_write(0x20000000,b''.join(k.encode()+b'\0'+v+b'\0' for k,v in files.items())+b'\0')
 out=bytearray()
 def uart(cpu,access,addr,size,value,data):
  if not live:out.append(value&255)
  elif value==30:
   while True:
    try:line=input('> ').encode('ascii')
    except EOFError:line=b'a'
    except UnicodeError:continue
    if len(line)<=255:break
    print('Limit 255 characters.')
   cpu.mem_write(0x200f0000,bytes([len(line)])+line)
  else:sys.stdout.write(chr(value&255))
 def stop(cpu,num,data):
  cpu.emu_stop()
 cpu.hook_add(UC_HOOK_MEM_WRITE,uart,begin=0x40004000,end=0x40004003)
 from unicorn import UC_HOOK_MEM_INVALID
 cpu.hook_add(UC_HOOK_MEM_INVALID,lambda c,a,b,d,e,f:print("bad",hex(b),hex(c.reg_read(UC_ARM_REG_SP))))
 cpu.hook_add(UC_HOOK_INTR,stop)
 sp,entry=struct.unpack('<II',cpu.mem_read(0,8))
 cpu.reg_write(UC_ARM_REG_SP,sp)
 cpu.emu_start(entry,0,timeout=0 if live else 90000000)
 return out.decode('ascii','replace')
if __name__=='__main__':
 if '--play' in sys.argv:
  print('APSTATS / Cortex-M33 simulation / W/S move, A back, D select, H help')
  run(interactive,True)
  sys.exit()
 log=run(driver)
 (root/'ARM-run.txt').write_text(log,encoding='ascii')
 print(log[-140:])
 assert 'ARM PASS 291' in log and '0.1586553' in log


