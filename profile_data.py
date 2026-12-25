
from pathlib import Path
import pandas as pd

DATA_DIR = Path("data/raw")

for file_path in DATA_DIR.glob("*.xls"):
    df = pd.read_excel(file_path)

    # Standardize the inconsistent region column name.
    df.columns = df.columns.str.strip().str.upper()
    df = df.rename(columns={"REGIN": "REGION"})

    print("\n" + "=" * 65)
    print(f"DATASET: {file_path.name}")
    print("=" * 65)

    print("\n1. Missing values:")
    print(df.isna().sum())

    print("\n2. Exact duplicate rows:")
    print(df.duplicated().sum())

    print("\n3. Duplicate school names:")
    print(df["NOM_ETABLISSENTFR"].duplicated().sum())

    print("\n4. Unique provinces:")
    print(df["PROVINCE"].nunique())

    print("\n5. Unique regions:")
    print(df["REGION"].nunique())

    print("\n6. Province-region combinations:")
    print(
        df[["PROVINCE", "REGION"]]
        .drop_duplicates()
        .sort_values(["REGION", "PROVINCE"])
        .to_string(index=False)
    )
