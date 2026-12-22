from pathlib import Path
import json, sys
root=Path(__file__).resolve().parents[1]
combo=json.loads((root/'catalog/combinations.json').read_text())
langs=json.loads((root/'catalog/languages.json').read_text())
assert combo['count']==900 and len(combo['combinations'])==900
assert len(langs['families'])==30
ids=set()
for item in combo['combinations']:
    assert item['id'] not in ids; ids.add(item['id'])
    p=root/item['source']; assert p.is_file(), p
    text=p.read_text(errors='replace')
    assert item['capability'] in text, p
print(json.dumps({'families':30,'adapters':900,'catalog':'valid'},sort_keys=True))
