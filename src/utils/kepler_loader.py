import os
from pathlib import Path
import numpy as np
import lightkurve as lk
from astropy.io import fits
from astroquery.mast import Observations


def download_kepler_lightcurves(kic, outdir):
    """
    Download all official Kepler PDCSAP/SAP lightcurve files for a given KIC.
    Saves them into the target directory and returns the list of paths.
    """

    outdir = Path(outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    print(f"\nQuerying MAST for KIC {kic}...")

    obs = Observations.query_criteria(
        target_name=f"KIC {kic}",
        obs_collection="Kepler",
        dataproduct_type="timeseries"
    )

    if len(obs) == 0:
        print("  → No Kepler observations found.")
        return []

    products = Observations.get_product_list(obs)

    # Select official Kepler lightcurve files: *.llc.fits
    mask = products["productFilename"].astype(str).str.endswith("llc.fits")
    lc_products = products[mask]

    if len(lc_products) == 0:
        print("  → No official PDCSAP/SAP lightcurves available.")
        return []

    print(f"  → Found {len(lc_products)} official Kepler lightcurve files.")

    # Download files
    manifest = Observations.download_products(
        lc_products,
        mrp_only=True,
        download_dir=str(outdir),
        cache=True
    )

    downloaded_files = [
        Path(row["Local Path"]) for row in manifest
        if isinstance(row["Local Path"], str) and row["Local Path"].endswith(".fits")
    ]

    print(f"  → Downloaded {len(downloaded_files)} FITS files.")
    return downloaded_files


def load_kepler_lc(kic, base_dir="data_processed/lightcurves"):
    """
    Loads a stitched Kepler lightcurve for a given KIC.
    Downloads data if missing.
    Returns: LightCurve object.
    """
    target_dir = Path(base_dir) / str(kic)
    target_dir.mkdir(parents=True, exist_ok=True)

    # Check local files
    fits_files = sorted(target_dir.glob("*.fits"))

    if len(fits_files) == 0:
        print(f"No local lightcurves found for KIC {kic}. Downloading...")
        fits_files = download_kepler_lightcurves(kic, target_dir)

    if len(fits_files) == 0:
        raise RuntimeError(f"No usable Kepler lightcurve files for KIC {kic}")

    # Load using Lightkurve
    lc_list = []
    print(f"\nLoading {len(fits_files)} lightcurves for KIC {kic}...")

    for f in fits_files:
        try:
            lc = lk.read(f)
            lc_list.append(lc)
        except Exception as e:
            print(f"Skipping bad file {f.name}: {e}")

    if len(lc_list) == 0:
        raise RuntimeError("All downloaded lightcurves failed to load.")

    # Stitch the collection
    lc_stitched = (
        lk.LightCurveCollection(lc_list)
        .stitch()
        .remove_nans()
        .normalize()
    )

    print("Lightcurve stitching complete.")
    return lc_stitched

