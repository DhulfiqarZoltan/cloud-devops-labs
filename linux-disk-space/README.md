# Linux disk space: df and du

Author: Dr. Alwahab Dhulfiqar Zoltan

## What you will learn
Check filesystem capacity, measure folders, include hidden data, diagnose a wrong path, inspect before cleanup. This lab creates only 36 MiB (48 MiB for the exercise); it does not fill a filesystem or reproduce an actual ENOSPC incident.

## Requirements and setup
Ubuntu 24.04 VM or Ubuntu WSL2; on macOS use an Ubuntu VM. Python 3, Bash, GNU coreutils, unzip. At least 128 MiB free. No paid resources or cloud account. If necessary: `sudo apt-get update` then `sudo apt-get install -y python3 coreutils unzip`. Read the supplied scripts before running them.

[Download ZIP](https://github.com/DhulfiqarZoltan/cloud-devops-labs/raw/refs/heads/main/linux-disk-space-lab.zip). Extract into your Linux home directory as `~/linux-disk-space-lab`. Keep the script files and guide; the setup generates a separate `work` directory. Do not copy commands into unrelated folders. The `work` name must not already exist. Setup refuses to overwrite it.

## Follow the demo

### 3. Open your extracted lab folder

```bash
cd ~/linux-disk-space-lab
```

Extract the archive into your Linux home directory, then change into this folder. The tilde means your home. On a Mac, run the commands inside your Ubuntu virtual machine, rather than assuming macOS tools have identical options. Keep this terminal open and compare your results with the guide.

### 4. Confirm where you are

```bash
pwd
```

Print the current working directory. Most commands in this lesson use relative paths. That means their meaning depends on where your shell is standing. Before measuring or cleaning anything, verify the location. The recording uses a learner account; your home path will usually contain your own username.

### 5. Inspect the supplied files

```bash
ls
```

You should see setup dot py, cleanup dot py, the read me, the exercise solution, and a license. Setup generates small local files. Cleanup removes only the generated lab files after checking their marker and names. Read the guide before running either script. No downloaded executable or cloud service is needed.

### 6. Check the tools

```bash
python3 --version; df --version | head -n 1
```

Confirm Python and GNU disk free are available. Your version numbers may differ. The app from our previous labs is not needed today: we are diagnosing storage directly. If a command is missing, use the Ubuntu installation instructions in the guide, then return to this same folder.

### 7. Check filesystem capacity

```bash
df -h .
```

Disk free reports the filesystem containing the dot, our current directory. Read size, used, available, and use percent. The human readable option adds units. These figures describe the filesystem, not the size of this folder. The container recording shares storage with its host, so your capacity will differ.

### 8. Create a small disposable dataset

```bash
python3 setup.py
```

Setup creates thirty six mebibytes of data: eight in logs, twenty four in cache, and four in a hidden folder. It checks free space first and refuses to overwrite an existing work folder. This is a safe measurement exercise, not a demonstration that deliberately exhausts your disk.

### 9. Enter the generated work directory

```bash
cd work
```

Now enter work. This folder contains only generated practice data. Remember that relative names are resolved here. We will compare visible folders with hidden entries. A hidden file is a naming convention in Linux: its name starts with a dot. Hidden does not mean encrypted or inaccessible.

### 10. See the visible folders

```bash
ls
```

Only cache and logs appear in the normal listing. That does not prove they are the only contents. A common investigation mistake is to measure what is visible and assume nothing else exists. We will first measure these two names, then explicitly include hidden entries and the whole directory.

### 11. Measure selected folder usage

```bash
du -sh logs cache
```

Disk usage estimates allocated file space. The s option gives one summary per argument; h adds readable units. Cache is larger than logs in this dataset. Small allocation overhead can change the displayed values, so compare the order and units rather than copying the exact figures from the recording.

### 12. Make a common wrong-path error

```bash
du -sh log
```

Here is our intentional error. We typed log instead of logs. Disk usage reports that the path does not exist and returns a nonzero exit status. This is not a permission problem and does not mean the disk has failed. Read the named path before changing permissions or trying administrator access.

### 13. Read the exit status immediately

```bash
echo $?
```

Dollar question mark contains the previous command exit status. Read it immediately, because running another command replaces it. One here indicates our measurement failed. The error message already points to the missing log path. Next we will collect directory evidence and correct just the spelling.

### 14. Confirm the real names

```bash
pwd; ls -la
```

Print the location and a complete listing. Now logs is visible with its final s. We also discover dot hidden and the lab ownership marker. The a option includes dot entries. The l option shows details. Our diagnosis is specific: correct the folder name; no permission change is needed.

### 15. Fix the path and retest

```bash
du -sh logs
```

The corrected command succeeds and reports the logs total. We changed one thing and verified the result. This is the same troubleshooting habit from our earlier lessons: observe, identify the cause, apply a targeted fix, and retest. Typing sudo would not have repaired a nonexistent filename.

### 16. Measure the whole work folder

```bash
du -sh .
```

The dot selects the whole current directory. Disk usage walks its tree, including hidden contents. Its total is larger than just logs plus cache because the hidden dataset and allocation overhead are included. We are measuring the directory tree, not the capacity of the filesystem beneath it.

### 17. Inspect one level at a time

```bash
du -h --max-depth=1 .
```

The GNU maximum depth option prints the current total and each immediate subdirectory total. It still traverses below those directories to calculate usage. The limit controls displayed depth, not how far measurement reads. Hidden now has its own row, so the extra space is no longer mysterious.

### 18. Sort readable sizes correctly

```bash
du -h --max-depth=1 . | sort -h
```

Pipe the output into human numeric sort. This understands unit suffixes such as M and G. A plain alphabetical sort can put readable sizes into a misleading order. The dot row is the parent total, not another sibling folder; do not add it again to the child totals.

### 19. Compare df and du side by side

```bash
df -h .; du -sh .
```

Look at the two outputs together. Disk free describes the containing filesystem. Disk usage estimates this selected tree. They answer different questions and are not expected to match. Files elsewhere on the filesystem, reserved space, deleted open files, and filesystem accounting can also affect comparisons in real investigations.

### 20. Check inode capacity too

```bash
df -i .
```

A filesystem can also run out of file identifiers, called inodes, even when byte space remains. The i option reports inode usage. Our small dataset will not exhaust them. If a real system reports no space while bytes look available, this is one additional check, not an instruction to delete system files.

### 22. Return to the lab root

```bash
cd ..; pwd
```

Move up one directory and confirm the path. Our cleanup script sits beside setup, outside work. The cleanup path is anchored to the script location, but checking your shell location still prevents confusion. We will remove only the explicitly recognized generated entries, never run a broad recursive delete on your home.

### 23. Clean only verified lab data

```bash
python3 cleanup.py
```

The script checks the lab marker, rejects symbolic links, and refuses unexpected names before removing anything. If it refuses, read its message and inspect the folder manually. This guard is for our tiny practice dataset. It is not a general purpose cleanup tool for an application or production server.

### 24. Verify the cleanup

```bash
test ! -e work && echo "Lab data removed"
```

The test confirms work is absent and prints our success message. Your scripts and written guide remain. A second setup run is now possible. We did not expect a dramatic change in the filesystem percentage: a few mebibytes can be too small to affect the rounded display on a large disk.

## Independent exercise
From the lab root, after cleanup:

```bash
python3 setup.py --exercise
cd work
```

Predict the size order for `.hidden`, `logs`, `exports`, and `cache`. Measure all immediate subdirectories, including hidden ones, sorted by human-readable size. Explain why the `.` total is not an extra folder, why `df` and `du` differ, and why the largest directory is not automatically disposable. Return to the lab root and clean only the generated lab data. Try before opening [SOLUTION.md](SOLUTION.md).

## Notes
`df -h .` reports the filesystem containing this path. `du -sh .` estimates allocated usage of this tree, including hidden contents. Exact allocations, units, rounding and inode values depend on the filesystem. `du --max-depth=1` limits printed depth, not traversal. Errors may make totals incomplete; don't ignore permission or missing-path errors. Deleted-but-open files, reserved blocks and files elsewhere can explain differences; this lab does not simulate those conditions. No production deletion or generic recursive removal command is used.

## Official documentation
- https://www.gnu.org/software/coreutils/manual/html_node/df-invocation.html
- https://www.gnu.org/software/coreutils/manual/html_node/du-invocation.html
- https://www.gnu.org/software/coreutils/manual/html_node/sort-invocation.html
- https://www.gnu.org/software/bash/manual/html_node/Special-Parameters.html
- https://docs.python.org/3/library/shutil.html#shutil.disk_usage
