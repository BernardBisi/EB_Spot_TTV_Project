# src/utils/villanova_downloader.py
from pathlib import Path
import requests


def download_villanova_lc(kic: int,
                          outdir: Path | str = "data_raw/villanova_lc") -> Path | None:
    """
    Download ONLY the main Villanova Kepler EB light curve file:
        <KIC>.00.lc.data

    Parameters
    ----------
    kic : int
        KIC identifier.
    outdir : Path or str
        Directory to store downloaded file.

    Returns
    -------
    Path or None
        File path if downloaded or already exists, else None.
    """
    kic = int(kic)
    kic_str = f"{kic:08d}"

    # Villanova URL for LC data (always version .00)
    url = f"https://keplerebs.villanova.edu/data/?k={kic_str}.00&cadence=lc&data=data"

    outdir = Path(outdir) / kic_str
    outdir.mkdir(parents=True, exist_ok=True)

    outfile = outdir / f"{kic_str}.00.lc.data"

    # Skip if already downloaded
    if outfile.exists():
        print(f"✔ Already exists: {outfile}")
        return outfile

    print(f"⬇ Downloading KIC {kic} from:\n   {url}")

    try:
        r = requests.get(url, timeout=20)
        r.raise_for_status()

        # Villanova returns HTML when file doesn't exist (status=200!)
        if b"<html" in r.content[:1000].lower():
            print(f"❌ File does not exist for KIC {kic}")
            return None

    except Exception as e:
        print(f"❌ Download failed for KIC {kic}: {e}")
        return None

    # Save content
    outfile.write_bytes(r.content)
    print(f"✔ Saved: {outfile}")

    return outfile


if __name__ == "__main__":
    import sys
    if len(sys.argv) == 2:
        download_villanova_lc(int(sys.argv[1]))
    else:
        print("Usage: python -m src.utils.villanova_downloader <KIC>")

