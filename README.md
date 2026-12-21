# oom-victims

List processes killed by the Linux OOM killer and their anonymous RSS.

Pipe kernel logs from `journalctl -k`. Only matches kill summaries that include anon-rss. An empty result does not rule out an OOM event.

## Try it

Requires Python 3.10+ with no third-party packages. Run from the downloaded repository.

```sh
python3 oom-victims.py < example.txt
```

```text
PID 123 worker 4.0 MiB anonymous RSS
```

Replace example.txt with your own input or pipe text to the script.

## JSON Lines

Write OOM victim memory usage as newline-delimited JSON for use in scripts. The default text output stays unchanged.

```sh
python3 oom-victims.py --jsonl < example.txt
```

First output record

```json
{"pid": 123, "process": "worker", "anon_rss_kib": 4096}
```

## Test

Run `python3 test_cli.py` to check the command line examples.
