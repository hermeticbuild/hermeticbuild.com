#!/usr/bin/env python3
"""Deploy the committed website files to Cloudflare Workers."""

import argparse
from io import BytesIO
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    archive = subprocess.run(
        ["git", "archive", "--format=zip", "HEAD:website"],
        cwd=ROOT,
        check=True,
        stdout=subprocess.PIPE,
    )
    with TemporaryDirectory(prefix="hermeticbuild-cloudflare-") as directory:
        with ZipFile(BytesIO(archive.stdout)) as assets:
            assets.extractall(directory)
        command = ["wrangler", "deploy", "--assets", directory]
        if args.dry_run:
            command.append("--dry-run")
        subprocess.run(command, cwd=ROOT, check=True)


if __name__ == "__main__":
    main()
