import os
import subprocess
import sys
from pathlib import Path

from src.config import RAW_DATA


def main():
    for name in ("listings", "calendar", "reviews", "neighbourhoods"):
        path = Path(RAW_DATA) / f"{name}.csv"
        if not path.is_file():
            sys.exit(f"Missing input: {path}. Run python download_data.py first.")
        with path.open("rb") as source:
            if source.readline().startswith(b"version https://git-lfs.github.com/spec/"):
                sys.exit(f"{path} is a Git LFS pointer. Run python download_data.py first.")

    stages = (
        "ingestion",
        "cleaning",
        "transformation",
        "validation",
        "database",
        "warehouse",
        "analysis",
        "statistical_analysis",
        "ml_model",
    )
    root = Path(__file__).resolve().parent
    for stage in stages:
        print(f"Running {stage}", flush=True)
        subprocess.run(
            [sys.executable, root / "src" / f"{stage}.py"],
            check=True,
            env={**os.environ, "MPLBACKEND": "Agg"},
        )

    print("Pipeline completed")


if __name__ == "__main__":
    main()
