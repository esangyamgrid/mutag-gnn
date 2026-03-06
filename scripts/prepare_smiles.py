import pandas as pd

# Load original dataset
df = pd.read_csv("dataset.csv")

# Keep only the SMILES column
df_out = df[["SMILES"]]

# Rename to match what Streamlit expects
df_out.columns = ["smiles"]

# Save cleaned dataset
df_out.to_csv("smiles_upload.csv", index=False)

print("SMILES dataset prepared successfully!")