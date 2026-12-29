from pathlib import Path
import json, py_compile, sqlite3, tempfile, re
root=Path(__file__).resolve().parents[1]
combo=json.loads((root/'catalog/combinations.json').read_text())['combinations']
results={'checked':0,'pythonCompiled':0,'sqlExecuted':0,'photonicParsed':0}
with tempfile.TemporaryDirectory() as td:
    td=Path(td)
    for item in combo:
        p=root/item['source']; text=p.read_text(errors='replace'); results['checked']+=1
        assert item['capability'] in text and item['implementationStatus'] in text
        if item['languageFamily']=='python':
            py_compile.compile(str(p),cfile=str(td/(p.stem+'.pyc')),doraise=True); results['pythonCompiled']+=1
        elif item['languageFamily']=='sql':
            db=sqlite3.connect(':memory:'); db.executescript(text); db.close(); results['sqlExecuted']+=1
        elif item['languageFamily']=='photonic-dsl':
            assert re.search(r'mesh\s+\w+\s*\{',text) and 'stages = [encode, route, reduce, validate];' in text; results['photonicParsed']+=1
print(json.dumps(results,sort_keys=True))
