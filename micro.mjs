import fs from 'node:fs';
import path from 'node:path';
import {pathToFileURL} from 'node:url';
const dir=path.resolve(process.argv[2]);
const {loadMicroPython}=await import(pathToFileURL(path.join(dir,'micropython.mjs')));
const mp=await loadMicroPython({heapsize:192000, url:pathToFileURL(path.join(dir,'micropython.wasm')).href});
for(const file of fs.readdirSync('evo').filter(x=>x.endsWith('.py')))mp.FS.writeFile('/'+file,fs.readFileSync('evo/'+file));
mp.FS.writeFile('/cases.py',fs.readFileSync('cases.py'));
mp.runPython('import gc, cases, APRUN, APTOOLS, APINDEX');
mp.runPython('for i in range(8): print(i,len(APRUN.library(i)))');
mp.runPython('for code,v in cases.cases.items():\n print(code,len(cases.execute(code,v)))\n gc.collect()');
mp.runPython('gc.collect();print("Live bytes after tests",gc.mem_alloc())');

