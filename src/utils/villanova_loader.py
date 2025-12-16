# src/utils/villanova_loader.py

from pathlib import Path
import pandas as pd
import numpy as np

COLS = [
    "bjd", "phase", "raw_flux", "raw_err",
    "corr_flux", "corr_err", "dtr_flux", "dtr_err"
]


def load_villanova_lc(
    kic: int,
    base_dir: Path = Path("/home/bisio/EB_Spot_TTV_Project/data_raw/villanova_lc"),
    kind: str = "dtr"
):
    """
    Load Villanova Kepler EB light curve into numpy arrays + DataFrame.

    Parameters
    ----------
    kic : int
        Kepler Input Catalog ID.
    base_dir : Path
        Directory containing <KIC>/<KIC>.00.lc.data.
    kind : {"raw", "corr", "dtr"}
        Which flux series to return.

    Returns
    -------
    dict with:
        time : ndarray  (BJD)
        flux : ndarray
        flux_err : ndarray
        phase : ndarray
        df : pandas.DataFrame
    """
    kic_str = f"{kic:08d}"
    file_path = base_dir / kic_str / f"{kic_str}.00.lc.data"

    if not file_path.exists():
        raise FileNotFoundError(f"❌ LC file not found for KIC {kic}: {file_path}")

    df = pd.read_csv(
        file_path,
        sep=r"\s+",
        comment="#",
        names=COLS,
        engine="python"
    )

    # Remove bad rows
    df = df.replace([np.inf, -np.inf], np.nan).dropna()

    time = df["bjd"].values
    phase = df["phase"].values

    if kind == "raw":
        flux = df["raw_flux"].values
        flux_err = df["raw_err"].values

    elif kind == "corr":
        flux = df["corr_flux"].values
        flux_err = df["corr_err"].values

    else:  # default: "dtr"
        flux = df["dtr_flux"].values
        flux_err = df["dtr_err"].values

    return {
        "time": time,
        "phase": phase,
        "flux": flux,
        "flux_err": flux_err,
        "df": df
    }

