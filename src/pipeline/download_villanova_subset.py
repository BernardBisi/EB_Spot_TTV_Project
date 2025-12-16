# src/pipeline/download_villanova_subset.py

import pandas as pd
from pathlib import Path
from src.utils.villanova_downloader import download_villanova_lc


def load_candidate_list(path: str | Path) -> list[int]:
    """Load a list of KIC IDs from KEBC or another pilot catalog."""
    df = pd.read_csv(path)
    return df["KIC"].astype(int).tolist()


def main():
    catalog_path = Path("data_processed/catalogs/pilot_candidates.csv")

    print("📄 Loading pilot candidate list...")
    kics = load_candidate_list(catalog_path)
    print(f"Found {len(kics)} pilot candidates.\n")

    success = []
    failed = []

    for kic in kics:
        print("-------------------------------------")
        print(f"➡ Downloading KIC {kic}")

        outfile = download_villanova_lc(kic)

        if outfile is not None:
            success.append(kic)
        else:
            failed.append(kic)

    print("====================================")
    print("📥 Download Summary")
    print("====================================")
    print(f"✔ Successful downloads: {len(success)}")
    print(f"❌ Failed downloads:     {len(failed)}")

    if failed:
        print("Failed KICs:", failed)

    print("====================================")


if __name__ == "__main__":
    main()

