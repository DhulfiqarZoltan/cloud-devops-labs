# Author: Dr. Alwahab Dhulfiqar Zoltan
"""Create at most 48 MiB of disposable lab data; never fill a filesystem."""
from pathlib import Path
import argparse,shutil
A='Dr. Alwahab Dhulfiqar Zoltan'
root=Path(__file__).resolve().parent/'work'
p=argparse.ArgumentParser();p.add_argument('--exercise',action='store_true');args=p.parse_args()
if root.exists():raise SystemExit('work already exists. Inspect it, then use cleanup.py before setup.')
if shutil.disk_usage(root.parent).free<128*1024**2:raise SystemExit('Need at least 128 MiB free before starting.')
root.mkdir();(root/'.lab-owner').write_text(A+'\n')
sizes={'logs/app.log':8,'cache/data.bin':24,'.hidden/state.bin':4}
if args.exercise:sizes['exports/report.bin']=12
block=((A+' | disposable Linux disk-space teaching data\n').encode()*20000)[:1024*1024]
# Build a full MiB block with authored text; allocated data, not a sparse truncate.
block=(block*((1024*1024)//len(block)+1))[:1024*1024]
for rel,mib in sizes.items():
 path=root/rel;path.parent.mkdir(exist_ok=True)
 with path.open('wb') as f:
  for _ in range(mib):f.write(block)
print('Created work: '+str(sum(sizes.values()))+' MiB of disposable data.')
print('Author: '+A)
