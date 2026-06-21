#!/usr/bin/env python3

import subprocess
import sys
from datetime import datetime
from pathlib import Path

SSH_CONFIG_HOST = "ssh-config"
REMOTE_SOURCE = "/source/public_html/"
LOCAL_DEST = "./public_html/"
EXCLUDES = [
    "wp-content/cache",
    "error_log",
]


def run_backup():
    cmd = [
        "rsync",
        "-Pav",
        "--delete",
        *[f"--exclude={e}" for e in EXCLUDES],
        f"{SSH_CONFIG_HOST}:{REMOTE_SOURCE}",
        LOCAL_DEST,
    ]

    print(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] Starting backup")
    print(f"  Source : {SSH_CONFIG_HOST}:{REMOTE_SOURCE}")
    print(f"  Dest   : {Path(LOCAL_DEST).resolve()}")
    print(f"  Command: {' '.join(cmd)}\n")

    result = subprocess.run(cmd)

    if result.returncode == 0:
        print(f"\n[{datetime.now():%Y-%m-%d %H:%M:%S}] Backup completed successfully.")
    else:
        print(
            f"\n[{datetime.now():%Y-%m-%d %H:%M:%S}] Backup failed (exit code {result.returncode}).",
            file=sys.stderr,
        )
        sys.exit(result.returncode)


if __name__ == "__main__":
    run_backup()
