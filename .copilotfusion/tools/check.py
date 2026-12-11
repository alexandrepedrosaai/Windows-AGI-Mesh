from pathlib import Path
import compileall, subprocess, sys
root=Path(__file__).resolve().parents[1]
if not compileall.compile_dir(root/'src',quiet=1): raise SystemExit(1)
r=subprocess.run([sys.executable,'-m','unittest','discover','-s','tests','-v'],cwd=root,env={**__import__('os').environ,'PYTHONPATH':str(root/'src')})
raise SystemExit(r.returncode)
