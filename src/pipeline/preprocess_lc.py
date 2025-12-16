import numpy as np
from utils.io_tools import load_fits_lc
from utils.eclipse_tools import identify_eclipse_windows
from astropy.stats import sigma_clipped_stats

def preprocess_lightcurve(fits_path, window_width=0.2):
    """
    Load + clean + identify eclipse windows.
    Returns dict suitable for saving to processed directory.
    """
    data = load_fits_lc(fits_path)

    t = data["time"]
    f = data["flux"]
    q = data["quality"]

    # Quality filtering
    mask = (q == 0)
    t, f = t[mask], f[mask]

    # Sigma clipping
    mean, med, std = sigma_clipped_stats(f, sigma=4)
    clipmask = np.abs(f - med) < 4*std

    t, f = t[clipmask], f[clipmask]

    # Eclipse detection
    windows = identify_eclipse_windows(t, f, width=window_width)

    return {
        "time": t,
        "flux": f,
        "eclipse_windows": windows
    }

