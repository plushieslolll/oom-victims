#!/usr/bin/env python3
"""List processes killed by the Linux OOM killer and their anonymous RSS"""
import json
import sys
import re

jsonl = sys.argv[1:2] == ['--jsonl']
if jsonl:
    del sys.argv[1]

if sys.argv[1:] in (["-h"], ["--help"]):
    print("Usage: python3 oom-victims.py [--jsonl] < kernel.log")
    print(__doc__)
    print('Use --jsonl first for one JSON object per result.')
    print('Pipe kernel logs from journalctl -k. Only matches kill summaries that include anon-rss. An empty result does not rule out an OOM event.')
    print('Example: python3 oom-victims.py < example.txt')
    sys.exit(0)

for line in sys.stdin:
    m = re.search(r'Killed process (\d+) \((.*?)\) (?=total-vm:|anon-rss:|file-rss:).*?anon-rss:(\d+)kB',line)
    if m:
        if jsonl:
            print(json.dumps({
                'pid': int(m[1]),
                'process': m[2],
                'anon_rss_kib': int(m[3]),
            }, allow_nan=False))
        else:
            print(f'PID {m[1]} {m[2]} {int(m[3])/1024:.1f} MiB anonymous RSS')
