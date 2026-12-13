# Author: Dr. Alwahab Dhulfiqar Zoltan
"""Remove only this lab's verified generated files; refuse unexpected contents."""
from pathlib import Path
A='Dr. Alwahab Dhulfiqar Zoltan';root=Path(__file__).resolve().parent/'work'
if not root.exists():raise SystemExit('No generated work directory to clean.')
if root.is_symlink() or (root/'.lab-owner').is_symlink():raise SystemExit('Refusing symlink.')
if not (root/'.lab-owner').is_file() or (root/'.lab-owner').read_text()!=A+'\n':raise SystemExit('Ownership marker missing or wrong.')
allowed={'.lab-owner','logs','logs/app.log','cache','cache/data.bin','.hidden','.hidden/state.bin','exports','exports/report.bin'}
items=list(root.rglob('*'))
if any(x.is_symlink() or str(x.relative_to(root)) not in allowed for x in items):raise SystemExit('Unexpected content; inspect manually. Nothing removed.')
for x in sorted(items,key=lambda p:len(p.parts),reverse=True):
 if x.is_dir():x.rmdir()
 else:x.unlink()
root.rmdir();print('Removed only verified generated lab data.')
