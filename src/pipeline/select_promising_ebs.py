import pandas as pd
from pathlib import Path

INPUT = Path("data_raw/catalogs/KEBC.csv")
OUTPUT = Path("data_processed/catalogs/pilot_candidates.csv")


def compute_spot_score(row):
    # High score → good target
    period_term = 1 / row["period"]          # slower rotators = weaker modulation
    temp_term = (6500 - row["Teff"]) / 6500  # cooler stars → more spots
    morph_term = 0.5 - abs(row["morph"] - 0.5)  # mid-morph best

    return period_term + temp_term + morph_term


def main():
    df = pd.read_csv(INPUT)

    print(f"Loaded {len(df)} EB entries from KEBC")

    # --- Apply selection filters ---
    df = df[df["period"] > 1.5]
    df = df[df["morph"].between(0.2, 0.8)]
    df = df[df["kmag"] < 15]
    df = df[df["Teff"].between(3500, 6500)]

    print(f"{len(df)} remain after physical filters")

    # --- Compute spot likelihood score ---
    df["spot_score"] = df.apply(compute_spot_score, axis=1)

    # Sort descending (best first)
    df_sorted = df.sort_values("spot_score", ascending=False)

    # Select top 20 for pilot
    pilot = df_sorted.head(20)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    pilot.to_csv(OUTPUT, index=False)

    print(f"Saved top 20 pilot candidates to:\n  {OUTPUT}")
    print(pilot[["KIC", "period", "Teff", "morph", "spot_score"]])


if __name__ == "__main__":
    main()

