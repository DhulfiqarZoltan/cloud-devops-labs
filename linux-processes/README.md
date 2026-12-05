# Linux Processes Lab: Find and Stop the Right Process
Author: Dr. Alwahab Dhulfiqar Zoltan

Run the same small Python app, diagnose `Address already in use`, identify the verified owner/PID, stop only your own server with TERM, and restart. English lab files accompany both English and Hungarian videos.

## Setup
Use an isolated Ubuntu 24.04 VM or Ubuntu on WSL2. On macOS use an Ubuntu VM. Bash, Python 3, curl, iproute2 and procps are required. No cloud account, paid service or extra Python package is needed.

```bash
sudo apt-get update
sudo apt-get install -y python3 curl iproute2 procps unzip
```

Download and extract `linux-processes-lab.zip` into your Linux home as `~/linux-processes-lab`. Keep ONE terminal open. Run server and curl in that SAME Linux environment. Never copy PIDs from a video. If port 8000 already belongs to an unfamiliar service, do not stop it: use a disposable fresh lab instead.

## Follow-along commands
### 3. Open the supplied folder
```bash
cd ~/linux-processes-lab
```
Keep this terminal open for the whole lab.

### 4. Inspect the files
```bash
ls
```
app.py • README.md • SOLUTION.md • LICENSE

### 5. Check your identity
```bash
whoami
```
Own account. Own lab process.

### 6. Check Python
```bash
python3 --version
```
No third-party Python packages.

### 7. Check the port before launch
```bash
ss -ltn 'sport = :8000'
```
No row below the header = no matching listener.

### 8. Start the first server
```bash
python3 app.py >app.log 2>&1 &
```
Background launch does not prove the app stayed alive.

### 9. Save this run’s PID
```bash
app_pid=$!
```
Run immediately after the background launch.

### 10. Verify the exact process
```bash
ps -p "$app_pid" -o pid,ppid,user,stat,args
```
PID + owner + command must match our app.

### 11. Job number versus PID
```bash
jobs -l
```
[1] is a shell job; PID is an operating-system identifier.

### 12. Prove the app responds
```bash
curl --noproxy "*" --fail --silent http://127.0.0.1:8000/health
```
Expected: OK

### 13. Try a second server on the same port
```bash
python3 app.py >second.log 2>&1
```
EXPECTED FAILURE • foreground command exits 1

### 14. Read the failed launch log
```bash
tail -n 4 second.log
```
Address already in use: inspect the existing listener.

### 15. Is the first server still alive?
```bash
ps -p "$app_pid" -o pid,user,args
```
Failed second launch ≠ stopped first server.

### 16. Connect the port to its process
```bash
ss -ltnp 'sport = :8000'
```
Listener PID must match the verified app PID.

### 17. See your own processes
```bash
ps -u "$(id -un)" -o pid,ppid,stat,etime,args
```
etime = elapsed wall time, not CPU time.

### 18. Compare the two logs
```bash
tail -n 3 app.log
```
app.log: healthy first server • second.log: failed second launch

### 20. Verify once more before signalling
```bash
ps -p "$app_pid" -o pid,user,args
```
Current PID + expected owner + expected command.

### 21. Request normal termination
```bash
kill -TERM "$app_pid"
```
TERM first • exact verified PID • no killall

### 22. Collect the background job status
```bash
wait "$app_pid"; wait_status=$?; printf "wait exit: %s\n" "$wait_status"
```
Expected wait status: 143 after TERM (signal 15).

### 23. Prove the listener is gone
```bash
ss -ltn 'sport = :8000'
```
No matching listener remains.

### 24. Restart into a fresh log
```bash
python3 app.py >restart.log 2>&1 &
```
Same app. Same port. New process.

### 25. Save the new PID
```bash
app_pid=$!
```
Overwrite the saved PID after every new launch.

### 26. Verify the restarted process
```bash
ps -p "$app_pid" -o pid,user,args
```
New PID; same expected owner and command.

### 27. Confirm recovery with a request
```bash
curl --noproxy "*" --fail --silent http://127.0.0.1:8000/health
```
Expected: OK • recovery verified.

### 28. Stop your restarted server
```bash
kill -TERM "$app_pid"; wait "$app_pid" 2>/dev/null || true
```
Clean up only the process you verified.

### 29. Final port check
```bash
ss -ltn 'sport = :8000'
```
Leave the lab with no server running.

## Interpret the intentional failure
The second foreground launch exits 1; `second.log` ends with `OSError: [Errno 98] Address already in use` on Ubuntu. The first server is still alive. Confirm its user, full command and PID with `ps`; match that PID to the listener from `ss -ltnp`. TERM is signal 15; Bash `wait` commonly returns 128+15=143 after signal termination. `jobs -l` shows this shell's job table; `[1]` is not a PID.

## If you paused or closed the terminal
Do not reuse stale PIDs or invent a variable. Inspect the current listener and its process identity again. Only stop a process you can verify belongs to this lab and your account. Do not use killall, broad pkill or forced KILL as a shortcut. Keep each launch's log separate. A missing process requires reading its log, not assuming launch succeeded.

## Independent exercise
Use `PORT=8080` and default loopback. Start one app and save its PID. Verify identity and `/health`. Try a second app on the same port into a separate log. Identify why it fails using both `ps` and `ss`; the first app must still be healthy. Verify before stopping it, confirm the port is clear, restart with a NEW saved PID, verify health, then clean up. Explain the difference between shell job number, PID and port. Try before opening SOLUTION.md.

## Official documentation
- ps: https://man7.org/linux/man-pages/man1/ps.1.html
- ss: https://man7.org/linux/man-pages/man8/ss.8.html
- Bash jobs, kill, wait: https://www.gnu.org/software/bash/manual/html_node/Job-Control-Builtins.html
- Python socket servers: https://docs.python.org/3.12/library/socketserver.html
- curl: https://curl.se/docs/manpage.html

Local teaching server only; loopback binding is retained throughout. All original files: Dr. Alwahab Dhulfiqar Zoltan. See LICENSE.
