# Disk-space exercise solution
Author: Dr. Alwahab Dhulfiqar Zoltan

```bash
# Start at ~/linux-disk-space-lab with no work directory.
python3 setup.py --exercise
cd work
du -h --max-depth=1 . | sort -h
df -h .
du -sh .
cd ..
python3 cleanup.py
test ! -e work && echo "Lab data removed"
```

Expected child order: `.hidden` (4 MiB payload), `logs` (8 MiB), `exports` (12 MiB), `cache` (24 MiB). Filesystem allocation overhead may alter displayed numbers. The `.` row is the complete parent tree (48 MiB payload plus overhead), not another sibling to add. df measures filesystem capacity; du estimates allocated file space in the selected tree. Never delete an application's cache without understanding ownership and its supported cleanup policy.
