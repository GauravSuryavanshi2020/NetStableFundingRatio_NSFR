import pandas as pd
from pathlib import Path

# File path (update this to your location)
file_path = r"E:\Job Application 2024\14May2025_updated CV\PwC\Calculations Demo\NSFR\NSFR_Input.csv"
out_path = str(Path(file_path).with_name(Path(file_path).stem + "_results.csv"))

# Read the CSV
df = pd.read_csv(file_path)
df.columns = [c.strip() for c in df.columns]  # remove extra spaces

# Calculate contribution of each line item
df['Contribution'] = df['Amount'] * df['Weight']

# Separate ASF and RSF
ASF_total = df.loc[df['Side'].str.upper() == 'ASF', 'Contribution'].sum()
RSF_total = df.loc[df['Side'].str.upper() == 'RSF', 'Contribution'].sum()

# Calculate NSFR
nsfr = ASF_total / RSF_total * 100 if RSF_total != 0 else float('inf')

# Print results
print("=== NSFR Calculation ===")
print(df)
print(f"\nASF total: {ASF_total:.2f}")
print(f"RSF total: {RSF_total:.2f}")
print(f"NSFR (%): {nsfr:.2f}")

# Save results to CSV
df.to_csv(out_path, index=False)
print(f"\nDetailed results saved to: {out_path}")
