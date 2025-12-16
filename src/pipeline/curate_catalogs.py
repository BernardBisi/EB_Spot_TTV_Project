import pandas as pd
import os

# Define paths
raw_dir = "data_raw/catalogs"
processed_dir = "data_processed/catalogs"
os.makedirs(processed_dir, exist_ok=True)

# 1. Load KEBC
# Warning: If your CSV header is "#KIC, ...", using comment='#' might skip the header entirely.
# It is usually safer to load normally and strip the '#' from the column name string.
kebc_path = os.path.join(raw_dir, "KEBC.csv")
kebc = pd.read_csv(kebc_path, skip_blank_lines=True)

# 2. Load Rotation
rot_path = os.path.join(raw_dir, "kepler_rotation.csv")
rotation = pd.read_csv(rot_path)

# 3. Clean Column Names & Rename
# Strip whitespace from column names just in case
kebc.columns = kebc.columns.str.strip()
rotation.columns = rotation.columns.str.strip()

# Rename to common identifier
# Use .rename with errors='ignore' so it doesn't crash if the column is already clean
kebc.rename(columns={"#KIC": "KIC"}, inplace=True)
rotation.rename(columns={"KID": "KIC"}, inplace=True)

# 4. Ensure Types (Do this AFTER renaming so we use the new name 'KIC')
# utilizing errors='coerce' turns non-numeric garbage into NaN, preventing crashes
kebc["KIC"] = pd.to_numeric(kebc["KIC"], errors='coerce')
rotation["KIC"] = pd.to_numeric(rotation["KIC"], errors='coerce')

# Drop rows where KIC became NaN (optional, but good practice)
kebc.dropna(subset=["KIC"], inplace=True)
rotation.dropna(subset=["KIC"], inplace=True)

# Convert to integer now that they are clean
kebc["KIC"] = kebc["KIC"].astype(int)
rotation["KIC"] = rotation["KIC"].astype(int)

# 5. Merge
# (You only need to do this once)
merged = pd.merge(kebc, rotation, on="KIC", how="inner")
print(f"Number of matched targets: {len(merged)}")

# 6. Save full merged catalog
merged_file = os.path.join(processed_dir, "merged_kebc_rotation.csv")
merged.to_csv(merged_file, index=False)
print(f"Merged catalog saved to: {merged_file}")

# 7. Select pilot sample (~10 targets)
# Check if we have enough data to sample
if len(merged) >= 10:
    pilot = merged.sample(n=10, random_state=42)
else:
    pilot = merged
    print("Warning: Less than 10 matches found, saving all matches as pilot.")

pilot_file = os.path.join(processed_dir, "pilot_10.csv")
pilot.to_csv(pilot_file, index=False)
print(f"Pilot catalog saved to: {pilot_file}")
