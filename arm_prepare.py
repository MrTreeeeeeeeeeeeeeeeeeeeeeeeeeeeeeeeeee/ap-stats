import os,shutil
from pathlib import Path
ports=Path(os.environ['MPROOT'])/'ports'
p=ports/'aparm'
shutil.copytree(ports/'qemu-arm',p,dirs_exist_ok=True)
def fix(name,a,b):
 f=p/name
 s=f.read_text()
 assert a in s
 f.write_text(s.replace(a,b))
fix('Makefile','-mcpu=cortex-m3','-mcpu=cortex-m33')
fix('Makefile','$(ALL_OBJ_RUN) $(LIBS)','$(ALL_OBJ_RUN) --start-group $(LIBS) $(shell $(CC) $(CFLAGS) -print-file-name=libm.a) $(shell $(CC) $(CFLAGS) -print-file-name=libc.a) --end-group')
fix('mpconfigport.h','MICROPY_FLOAT_IMPL_FLOAT','MICROPY_FLOAT_IMPL_DOUBLE')
fix('main.c','uint32_t heap[16 * 1024 / 4];','static uint32_t heap[190 * 1024 / 4];')
fix('main.c','(char *)heap + 16 * 1024','(char *)heap + sizeof(heap)')
fix('main.c','''do_str("print('hello world!')", MP_PARSE_SINGLE_INPUT);''','do_str("import DRIVER", MP_PARSE_FILE_INPUT);')
fix('main.c','void gc_collect(void) {\n}', '''#include "lib/utils/gchelper.h"
void gc_collect(void) {
 gc_collect_start();
 gc_helper_collect_regs_and_stack();
 gc_collect_end();
}
const char *lookup(const char *name) {
 const char *p=(const char *)0x20000000;
 while (*p) {
  const char *data=p+strlen(p)+1;
  if (!strcmp(name,p)) return data;
  p=data+strlen(data)+1;
 }
 return NULL;
}''')
fix('main.c','mp_raise_OSError(MP_ENOENT);','''const char *s=lookup(filename);
 if(!s)mp_raise_OSError(MP_ENOENT);
 return mp_lexer_new_from_str_len(qstr_from_str(filename),s,strlen(s),0);''')
fix('main.c','return MP_IMPORT_STAT_NO_EXIST;', 'return lookup(path)?MP_IMPORT_STAT_FILE:MP_IMPORT_STAT_NO_EXIST;')
fix('Makefile',' --end-group',' $(shell $(CC) $(CFLAGS) -print-file-name=libnosys.a) --end-group')
fix('mps2.ld','    .data :','    .ARM.exidx : { __exidx_start = .; *(.ARM.exidx*) __exidx_end = .; } > RAM\n    _sidata = .;\n    .data :')
