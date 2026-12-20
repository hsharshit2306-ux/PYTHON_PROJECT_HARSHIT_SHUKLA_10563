# Name: HARSHIT SHUKLA
# Roll No: RU-25-10563
# Unit: 4
# Question: 4.1 - Multi-File Log Analyzer & Report Generator

import os
import re
from collections import Counter
from datetime import datetime

BASE = os.path.dirname(os.path.abspath(__file__))
LOG, REPORT, AUDIT = (os.path.join(BASE, f) for f in ("server.log", "report.txt", "audit.txt"))

SAMPLE_LOG = [
    "2026-01-10 08:00:01 INFO Server started on port 8080",
    "2026-01-10 08:00:05 INFO Database connection established",
    "2026-01-10 08:01:12 INFO User login successful for user admin",
    "2026-01-10 08:02:30 WARNING Disk usage above 80 percent",
    "2026-01-10 08:03:44 INFO Request processed successfully",
    "2026-01-10 08:05:10 ERROR Database connection timeout",
    "2026-01-10 08:05:15 INFO Retrying database connection",
    "2026-01-10 08:05:20 INFO Database connection established",
    "2026-01-10 08:07:42 WARNING Slow response from payment service",
    "2026-01-10 08:09:00 INFO User login successful for user guest",
    "2026-01-10 08:10:18 ERROR Failed to process request for user guest",
    "2026-01-10 08:11:03 INFO Request processed successfully",
    "2026-01-10 08:12:27 WARNING Memory usage above 75 percent",
    "2026-01-10 08:14:55 INFO Cache cleared successfully",
    "2026-01-10 08:15:40 ERROR Payment service unavailable",
    "2026-01-10 08:16:02 INFO Retrying payment service",
    "2026-01-10 08:16:09 INFO Payment service connection established",
    "2026-01-10 08:18:33 WARNING Disk usage above 85 percent",
    "2026-01-10 08:20:00 INFO Request processed successfully",
    "2026-01-10 08:21:45 INFO User logout successful for user admin",
    "2026-01-10 08:23:11 ERROR Unhandled exception in request handler",
    "2026-01-10 08:24:50 INFO Request processed successfully",
    "2026-01-10 08:26:30 INFO Backup completed successfully",
    "2026-01-10 08:30:00 INFO Server shutdown initiated",
]


def create_log():
    with open(LOG, "w") as f:                       # 'w' mode
        f.write("\n".join(SAMPLE_LOG) + "\n")


def analyse():
    lines = words = chars = 0
    levels = Counter()
    word_freq = Counter()
    with open(LOG, "r") as f:                       # 'r' mode
        for line in f:
            lines += 1
            words += len(line.split())
            chars += len(line)
            parts = line.split(maxsplit=3)          # date, time, level, message
            if len(parts) == 4:
                levels[parts[2]] += 1
                word_freq.update(re.findall(r"[a-z]+", parts[3].lower()))
    return lines, words, chars, levels, word_freq.most_common(5)


def write_report(lines, words, chars, levels, top5):
    with open(REPORT, "w") as f:
        f.write("SERVER LOG ANALYSIS REPORT\n" + "=" * 30 + "\n")
        f.write(f"Total lines      : {lines}\n")
        f.write(f"Total words      : {words}\n")
        f.write(f"Total characters : {chars}\n\nSeverity counts:\n")
        for lvl in ("INFO", "WARNING", "ERROR"):
            f.write(f"  {lvl:<8}: {levels[lvl]}\n")
        f.write("\nTop 5 most frequent words (message text):\n")
        for rank, (w, c) in enumerate(top5, 1):
            f.write(f"  {rank}. {w:<12} {c}\n")


def append_audit():
    with open(AUDIT, "a") as f:                     # 'a' mode
        f.write(f"Analysis executed at {datetime.now():%Y-%m-%d %H:%M:%S}\n")


def main():
    create_log()
    result = analyse()
    write_report(*result)
    append_audit()
    with open(REPORT) as f:
        print(f.read())
    print("Files generated: server.log, report.txt, audit.txt")


if __name__ == "__main__":
    main()