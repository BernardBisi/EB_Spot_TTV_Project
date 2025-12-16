import numpy as np
from astropy.io import fits
import pandas as pd
from pathlib import Path

def load_fits_lc(path):
    """
    Load Kepler/TESS FITS light curve.
    Returns dict containing time, flux, flux_err, quality.
    """
    with fits.open(path, memmap=False) as hdul:
        data = hdul[1].data
        time = data["TIME"]
        flux = data["PDCSAP_FLUX"]
        flux_err = data["PDCSAP_FLUX_ERR"]
        quality = data["SAP_QUALITY"]

    return {
        "time": np.array(time),
        "flux": np.array(flux),
        "flux_err": np.array(flux_err),
        "quality": np.array(quality),
    }


def save_numpy(obj, path):
    """Save numpy object (array or dict) to .npy file."""
    np.save(path, obj)


def load_numpy(path):
    """Load numpy object."""
    return np.load(path, allow_pickle=True).item()


def load_catalog(path):
    """Load CSV catalog as pandas DataFrame."""
    return pd.read_csv(path)


def ensure_dir(path):
    """Create directory if missing."""
    Path(path).mkdir(parents=True, exist_ok=True)

