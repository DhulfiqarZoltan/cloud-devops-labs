# Linux application logs: reproduce, diagnose, fix

Author / Szerző: Dr. Alwahab Dhulfiqar Zoltan

Ubuntu 24.04 or Ubuntu WSL2; Python 3, curl, GNU grep, sed and tail. This is a loopback-only learning server, not a production server. No cloud account or paid resource is needed.

Extract the ZIP, open a terminal inside `linux-app-logs`, and inspect the files. If tools are missing: `sudo apt update` then `sudo apt install python3 curl grep coreutils sed procps`. These install steps require your usual Ubuntu administrator permission; the lab itself does not. Use a fresh copy to avoid overwriting an old app.log. If port 8080 is occupied, use `LAB_PORT=8081 python3 -u app.py > app.log 2>&1 &` and replace 8080 in requests. Never kill an unknown process.

## The app is running. Why does it fail?

An application can be running and still fail when a student opens one feature. Today we will reproduce that problem locally, find the useful error in a real log, fix a file path, and prove that the report works again. Watch the terminal, then pause and repeat each step on your own laptop.

## Download the lab before starting

The first links in the description provide the complete downloadable package and the written guide. Use Ubuntu in a virtual machine, a Linux laptop, or Ubuntu under WSL two. You need Python three, curl, grep and tail. No paid service, cloud account, administrator command, or Python package installation is needed for the demo.

## Check the working directory

Extract the package and open a terminal inside linux app logs. Check your location before running commands. You should see the application, the report path configuration, and a data folder. The recording uses a fresh Ubuntu container with networking disabled. Only its internal loopback connection is used; nothing is exposed to the internet.

```bash
pwd; ls
```

## Inspect the tools

Confirm Python and curl are available. Your version numbers may differ from this recording. This is a local learning server built with the Python standard library. It is intentionally small so we can concentrate on Linux troubleshooting. If a tool is missing, follow your Ubuntu installation instructions before continuing; do not copy random installation commands from comments.

```bash
python3 --version; curl --version | head -n 1
```

## Start and capture both output streams

Start the application in the background. The greater than sign writes standard output into app dot log. Two greater than ampersand one sends standard error to the same destination. The final ampersand lets the shell continue. Immediately save the new process identifier. The unbuffered Python option helps output appear promptly when it is redirected.

```bash
python3 -u app.py > app.log 2>&1 & app_pid=$!; sleep 1
```

## Confirm the exact process

Inspect the process you just started. Check the user and command, not only the numeric identifier. Process numbers change every run, so never copy a number from the video. If the process is missing, inspect the log before continuing. A busy port could prevent startup; our previous Linux process lab explains how to investigate that separately.

```bash
ps -p "$app_pid" -o pid,user,args
```

## Test basic health

The health endpoint returns an HTTP success code and OK. That proves this request reached the local server and received a response. It does not prove that every application feature works. This endpoint checks basic responsiveness only. A deeper readiness check would need to test whatever dependencies are important for the real application.

```bash
curl -sS -i --max-time 3 http://127.0.0.1:8080/health
```

## Reproduce the failing report

Now request the report. The server responds with HTTP five hundred and asks us to inspect the log. This is the intended failure. Notice that curl still exits successfully by default when it receives an HTTP error response. Transport success and application success are different questions. We will make that distinction explicit next.

```bash
curl -sS -i --max-time 3 http://127.0.0.1:8080/report
```

## Make HTTP errors visible to the shell

Add the fail option so an HTTP error produces a nonzero exit status. Silent removes the progress meter, while show error keeps failure messages visible. The maximum time prevents an indefinite wait. You should now see curl report the five hundred response. This is useful in scripts that must distinguish a healthy result from a failed request.

```bash
curl -fsS --max-time 3 http://127.0.0.1:8080/report
```

## Read the last few log lines

Tail shows the most recent eight lines. Read the timestamp, severity, and message. The error says report failed and names a missing file inside data. The following request entry records status five hundred. These two lines connect a user-visible symptom with an application-level cause. Read both the error and the surrounding context.

```bash
tail -n 8 app.log
```

## Filter errors with line numbers

Grep selects lines containing the exact uppercase error label. The line number option tells us where each match appears in this file. This makes a large log easier to navigate, but filtering can hide context. The label is a convention chosen by the application, not a universal guarantee that every failure contains the same word.

```bash
grep -n "ERROR" app.log
```

## No matches is not a broken command

Try a warning search. There are no matching lines in this controlled demo, so grep returns one. That means no selected lines, not necessarily an unreadable file or a broken program. Grep uses zero for a match, one for no match, and normally two for an error. Read the exit status immediately if you need it.

```bash
grep -n "WARNING" app.log
```

## Inspect the failing configuration

The configuration points to data slash missing dot text. The directory listing shows report dot text instead. We now have a concrete explanation: the configured name does not match the available file. Changing permissions or restarting the laptop would not correct that spelling. Keep the fix narrow and tied to the evidence you collected.

```bash
cat report-path.txt; ls data
```

## Correct one configuration line

Replace only the incorrect relative path in the supplied lab configuration. This GNU sed command edits that one local file in place. The application reads this setting on each report request, so this particular fix does not require a restart. Other applications may cache configuration and need a documented reload or restart procedure.

```bash
sed -i 's|data/missing.txt|data/report.txt|' report-path.txt
```

## Verify the actual feature

Request the report again with the same fail-aware curl command. This time the body contains the student report and the shell sees success. We have verified the feature that originally failed. Do not stop after editing a file; repeat the original failing operation. A successful health check alone would have missed the difference.

```bash
curl -fsS --max-time 3 http://127.0.0.1:8080/report
```

## Old errors remain in the log

The old error is still present, followed by a newer successful request. A historical error does not prove that the application is currently failing. Compare timestamps and request status. In a busy production system you would also correlate request identifiers and service instances. This tiny local exercise keeps only one server and one student so the sequence is clear.

```bash
tail -n 5 app.log
```

## Watch new lines arrive

This compact demonstration starts tail following only new lines, sends a request, then stops the follower we started. On your laptop, a clearer method is to run tail in a second terminal and stop it with control C. The application continues running. Following a log is observation; it is not a command that repairs the application.

```bash
tail -n 0 -f app.log & tail_pid=$!; curl -fsS --max-time 3 http://127.0.0.1:8080/report; sleep 2; kill "$tail_pid"; wait "$tail_pid" 2>/dev/null || true
```

## Count successful request entries

Count log entries containing status equals two hundred. This counts matching lines in this file, not unique visitors, completed user journeys, or all possible application activity. A count is useful only when we understand what each record represents. Keep operational logs free of credentials and personal information; our teaching requests use only fixed public example paths.

```bash
grep -c "status=200" app.log
```

## Stop only the app you started

Check the saved process again, then terminate only that application. Waiting lets the shell collect its final status. This is why we saved the process identifier at startup and kept the same terminal open. Avoid broad process-name termination commands that could stop unrelated work. If you have lost the variable, identify the process again before acting.

```bash
ps -p "$app_pid" -o pid,user,args; kill "$app_pid"; wait "$app_pid" 2>/dev/null || true
```

## Independent exercise

Now practise without copying the solution. Make a fresh copy of the lab. Change the configured path to another nonexistent file inside data. Start the server, predict the health and report responses, and collect the relevant error with grep. Repair the path, repeat the report request, and explain why the old error remains in the log after recovery.

## A repeatable troubleshooting method

You have connected a failing request to a specific log message, corrected its cause, and verified the same feature again. Use this method in future container and cloud labs: reproduce, gather evidence, apply one justified fix, then retest. The complete lab, downloadable materials, and official documentation are linked in the description. Tell us which step needed the most practice.

## Official documentation / Hivatalos dokumentáció

- https://www.gnu.org/software/coreutils/manual/html_node/tail-invocation.html
- https://www.gnu.org/software/grep/manual/grep.html
- https://curl.se/docs/manpage.html
- https://docs.python.org/3/library/http.server.html

Keep app.log after stopping the server. No host files need deleting. / Leállítás után őrizd meg az app.log fájlt; más fájlt nem kell törölni.
