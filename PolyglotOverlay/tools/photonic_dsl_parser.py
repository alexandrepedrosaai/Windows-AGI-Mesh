from pathlib import Path
import re, sys
def parse(path):
    text=Path(path).read_text()
    required=['capability','runtime','platform','status','stages','security']
    if not re.search(r'mesh\s+\w+\s*\{',text): raise ValueError('missing mesh block')
    missing=[k for k in required if not re.search(rf'\b{k}\s*=',text)]
    if missing: raise ValueError('missing: '+','.join(missing))
    return {'valid':True,'path':str(path)}
if __name__=='__main__': print(parse(sys.argv[1]))
