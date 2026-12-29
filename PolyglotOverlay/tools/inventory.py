from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
files=[p for p in root.rglob('*') if p.is_file()]
lines=sum(len(p.read_text(errors='replace').splitlines()) for p in files)
print(json.dumps({'files':len(files),'lines':lines},sort_keys=True))
