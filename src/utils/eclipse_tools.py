import numpy as np
from scipy.signal import find_peaks

def identify_eclipse_windows(time, flux, width=0.2, n_sigma=3):
    """
    Identify approximate eclipse windows based on flux minima.

    Parameters
    ----------
    time : array
    flux : array
    width : float
        Size of window in days.
    n_sigma : float
        Depth threshold in sigma.

    Returns
    -------
    windows: list of (t_start, t_end)
    """
    fmed = np.nanmedian(flux)
    fsig = np.nanstd(flux)

    # Find deep dips
    thresh = fmed - n_sigma * fsig
    peaks, _ = find_peaks(-flux, height=-thresh)

    windows = []
    for p in peaks:
        t0 = time[p]
        windows.append((t0 - width/2, t0 + width/2))

    return windows


def is_in_eclipse(t, windows):
    """Return boolean mask for times falling inside any eclipse window."""
    mask = np.zeros_like(t, dtype=bool)
    for w0, w1 in windows:
        mask |= (t >= w0) & (t <= w1)
    return mask

