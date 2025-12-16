import numpy as np
from scipy.optimize import curve_fit
from utils.eclipse_tools import is_in_eclipse

def linear(x, m, c):
    return m*x + c

def measure_local_slope(time, flux, window):
    """
    Fit slope outside eclipse using a linear model.
    """
    mask = ~is_in_eclipse(time, [window])
    popt, _ = curve_fit(linear, time[mask], flux[mask])
    slope = popt[0]
    return slope

def measure_ttv(time, flux, window):
    """
    Approx TTV = (observed eclipse midpoint - expected midpoint)
    """
    mid = np.mean(window)
    mask = is_in_eclipse(time, [window])
    t_e = time[mask]
    f_e = flux[mask]

    # weighted centroid of eclipse dip
    ttv = np.average(t_e, weights=(1 - f_e/np.max(f_e)))
    return ttv - mid

