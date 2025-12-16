def fix_units(lc):
    """Fix known unit inconsistencies in Kepler FITS files for Lightkurve."""
    if hasattr(lc.flux, "unit"):
        try:
            lc.flux = lc.flux.to("electron/s")
        except Exception:
            lc.flux = lc.flux.value
    return lc

