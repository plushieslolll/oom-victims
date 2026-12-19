#!/usr/bin/env python3
"""List processes killed by the Linux OOM killer and their anonymous RSS"""
import sys
import re
for line in sys.stdin:
    m = re.search(r'Killed process (\d+) \((.*?)\) .*?anon-rss:(\d+)kB',line)
    if m:
        print(f'PID {m[1]} {m[2]} {int(m[3])/1024:.1f} MiB anonymous RSS')
