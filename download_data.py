"""Download the June 2026 New York City snapshot from Inside Airbnb."""

import gzip
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from src.config import RAW_DATA


BASE_URL = "https://data.insideairbnb.com/united-states/ny/new-york-city/2026-06-14"
FILES = {
    "listings.csv": "data/listings.csv.gz",
    "calendar.csv": "data/calendar.csv.gz",
    "reviews.csv": "data/reviews.csv.gz",
    "neighbourhoods.csv": "visualisations/neighbourhoods.csv",
}


def main():
    folder = Path(RAW_DATA)
    folder.mkdir(parents=True, exist_ok=True)
    for name, source in FILES.items():
        target = folder / name
        if target.is_file() and target.stat().st_size:
            with target.open("rb") as existing:
                if not existing.readline().startswith(b"version https://git-lfs.github.com/spec/"):
                    print(f"Using existing {target}")
                    continue

        print(f"Downloading {name}", flush=True)
        with TemporaryDirectory(dir=folder) as directory:
            downloaded = Path(directory) / Path(source).name
            subprocess.run(
                ["curl", "-fSL", "--retry", "3", "-o", str(downloaded), f"{BASE_URL}/{source}"],
                check=True,
            )
            if source.endswith(".gz"):
                csv_path = Path(directory) / name
                with gzip.open(downloaded, "rb") as csv, csv_path.open("wb") as output:
                    shutil.copyfileobj(csv, output)
            else:
                csv_path = downloaded
            csv_path.replace(target)


if __name__ == "__main__":
    main()
