import lightkurve as lk
from pathlib import Path

# List of all your EB KICs
targets = [
    10091703, 10924462, 6526545, 8005892, 9180282,
    10679505, 4852055, 7456992, 8432040, 9897710
]

lc_root = Path("/home/bisio/EB_Spot_TTV_Project/data_processed/lightcurves")
lc_root.mkdir(exist_ok=True, parents=True)

for kic in targets:
    print(f"\n=== Downloading KIC {kic} ===")
    target_dir = lc_root / str(kic)
    target_dir.mkdir(exist_ok=True)

    # Search Kepler data
    search = lk.search_lightcurve(f"KIC {kic}", author="Kepler", cadence="long")
    if len(search) == 0:
        print(f"  No Kepler LC found for {kic}")
        continue

    print(f"  Found {len(search)} quarters.")

    # Download everything
    lc_collection = search.download_all()
    if lc_collection is None:
        print("  Download failed, skipping.")
        continue

    # Save each quarter correctly
    for lc in lc_collection:
        quarter = lc.meta.get("QUARTER", "Unknown")
        out_file = target_dir / f"kic_{kic}_Q{quarter}.fits"
        lc.to_fits(out_file, overwrite=True)
        print(f"  Saved quarter Q{quarter}")

    print(f"=== Completed KIC {kic} ===")

print("\nAll downloads finished.")

