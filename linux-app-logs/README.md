# Linux application logs

Author: Dr. Alwahab Dhulfiqar Zoltan

[Download the complete runnable lab](../linux-app-logs-lab.zip). Extract as linux-app-logs and open a terminal there. Requires Ubuntu or WSL2, Python 3, curl, grep and tail.

Start: `python3 -u app.py > app.log 2>&1 & app_pid=$!`

Compare /health and /report using curl at http://127.0.0.1:8080. Inspect `tail -n 8 app.log` and `grep -n ERROR app.log`. Correct data/missing.txt to data/report.txt in report-path.txt, then retest /report. Stop your saved process with `kill "$app_pid"`.

Exercise: use another missing path, predict both responses, collect the error, repair and verify. Full English and Hungarian step-by-step guides and the solution are included in the ZIP.
