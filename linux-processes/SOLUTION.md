# Independent exercise solution
Author: Dr. Alwahab Dhulfiqar Zoltan

Use a clean lab and one Bash terminal. Do not copy a PID from any guide. If this port is already in use before starting, inspect it and choose a disposable clean environment.

```bash
cd ~/linux-processes-lab
ss -ltn 'sport = :8080'
PORT=8080 python3 app.py >exercise-first.log 2>&1 &
exercise_pid=$!
sleep 1
ps -p "$exercise_pid" -o pid,user,args
curl --noproxy '*' --fail --silent http://127.0.0.1:8080/health
PORT=8080 python3 app.py >exercise-second.log 2>&1
# Expected foreground exit: 1. Read the failure:
tail -n 4 exercise-second.log
ss -ltnp 'sport = :8080'
ps -p "$exercise_pid" -o pid,user,args
# Only after verifying this is your own lab app:
kill -TERM "$exercise_pid"
wait "$exercise_pid" 2>/dev/null || true
ss -ltn 'sport = :8080'
PORT=8080 python3 app.py >exercise-restart.log 2>&1 &
exercise_pid=$!
sleep 1
ps -p "$exercise_pid" -o pid,user,args
curl --noproxy '*' --fail --silent http://127.0.0.1:8080/health
kill -TERM "$exercise_pid"
wait "$exercise_pid" 2>/dev/null || true
ss -ltn 'sport = :8080'
```

The first process already held the loopback address/port, so the second bind failed. Stopping the verified owner released the socket. The restart opens the same port with a new PID. A shell job is Bash's local job-table entry; a PID identifies a process; a port identifies a transport endpoint, not a permanent application identity.
