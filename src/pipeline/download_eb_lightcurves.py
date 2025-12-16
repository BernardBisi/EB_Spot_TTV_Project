# src/pipeline/download_eb_lightcurves.py

import pandas as pd
from pathlib import Path
import lightkurve as lk
import numpy as np
import time

def download_lightcurves_for_catalog(
    catalog_relpath="data_processed/catalogs/pilot_10.csv",
    out_relpath="data_processed/lightcurves",
    max_targets=None,
):
    """
    Download Kepler long-cadence light curves for a list of EBs.

    Parameters
    ----------
    catalog_relpath : str
        Relative path (from project root) to CSV with at least a 'KIC' column.
    out_relpath : str
        Relative path to directory where lightcurves will be stored.
    max_targets : int or None
        If set, limit to first N targets (useful for testing).
    """
    project_root = Path(__file__).resolve().parents[2]  # go from src/pipeline/ -> project root
    catalog_path = project_root / catalog_relpath
    out_dir = project_root / out_relpath
    out_dir.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(catalog_path)
    if max_targets is not None:
        df = df.iloc[:max_targets]

    print(f"Loaded catalog with {len(df)} targets from {catalog_path}")

    for _, row in df.iterrows():
        kic = int(row["KIC"])
        target_dir = out_dir / str(kic)
        target_dir.mkdir(exist_ok=True)

        print(f"\n=== KIC {kic} ===")

        # Skip if we already have FITS files
        if any(target_dir.glob("*.fits")):
            print("  -> FITS files already exist, skipping download.")
            continue

        try:
            search = lk.search_lightcurve(f"KIC {kic}", author="Kepler", cadence="long")
        except Exception as e:
            print(f"  -> Search failed: {e}")
            continue

        if len(search) == 0:
            print("  -> No Kepler LC products found.")
            continue

        print(f"  -> Found {len(search)} lightcurve products. Downloading...")
        try:
            lc_collection = search.download_all()
        except Exception as e:
            print(f"  -> Download failed: {e}")
            continue

        if lc_collection is None or len(lc_collection) == 0:
            print("  -> Download returned empty collection.")
            continue

        valid_lcs = []
        for lc in lc_collection:
            try:
                flux = lc.flux
                if flux is None or not np.any(np.isfinite(flux)):
                    print("  -> Skipping quarter with no finite flux.")
                    continue

                quarter = lc.meta.get("QUARTER", "Unknown")
                fname = target_dir / f"kic_{kic}_Q{quarter}.fits"
                lc.write(fname, overwrite=True)
                valid_lcs.append(lc)
            except Exception as e:
                print(f"  -> Error handling a quarter: {e}")

        print(f"  -> Saved {len(valid_lcs)} valid quarters to {target_dir}")
        time.sleep(1)  # be polite to MAST

if __name__ == "__main__":
    download_lightcurves_for_catalog()

