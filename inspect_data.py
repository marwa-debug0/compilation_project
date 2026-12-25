
from pathlib import Path
import pandas as pd

DATA_DIR = Path("data/raw")

for file_path in DATA_DIR.glob("*.xls"):
    print(f"\n{'=' * 60}")
    print(f"FILE: {file_path.name}")
    print("=" * 60)

    excel = pd.ExcelFile(file_path)

    for sheet_name in excel.sheet_names:
        df = pd.read_excel(
            file_path,
            sheet_name=sheet_name
        )

        print(f"\nSHEET: {sheet_name}")
        print(f"Rows: {len(df)}")
        print(f"Columns: {len(df.columns)}")
        print("\nColumn names:")
        print(df.columns.tolist())

        print("\nData types:")
        print(df.dtypes)

        print("\nFirst 5 rows:")
        print(df.head().to_string(index=False))
