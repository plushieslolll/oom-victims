#!/usr/bin/env python3
"""List processes killed by the Linux OOM killer and their anonymous RSS"""
import sys
import re

if sys.argv[1:] in (["-h"], ["--help"]):
    print("Usage: python3 oom-victims.py < kernel.log")
    print(__doc__)
    print('Pipe kernel logs from journalctl -k. Only matches kill summaries that include anon-rss. An empty result does not rule out an OOM event.')
    print('Example: python3 oom-victims.py < example.txt')
    sys.exit(0)

for line in sys.stdin:
    m = re.search(r'Killed process (\d+) \((.*?)\) (?=total-vm:|anon-rss:|file-rss:).*?anon-rss:(\d+)kB',line)
    if m:
        print(f'PID {m[1]} {m[2]} {int(m[3])/1024:.1f} MiB anonymous RSS')
