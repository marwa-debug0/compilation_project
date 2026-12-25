
from pathlib import Path
import pandas as pd

DATA_DIR = Path("data/raw")

datasets = {
    "primary": "etab-ensprimaire-public-men-2.xls",
    "middle": "etab-ensseccollegial-public.xls",
    "high": "etab-enssecqualifiant-public-men.xls",
}

frames = []

for level, filename in datasets.items():
    path = DATA_DIR / filename
    df = pd.read_excel(path)

    df.columns = df.columns.str.strip().str.upper()
    df = df.rename(columns={"REGIN": "REGION"})

    df["EDUCATION_LEVEL"] = level
    df["SOURCE_FILE"] = filename

    frames.append(df)

all_schools = pd.concat(frames, ignore_index=True)

# 1. Exact duplicate records in the primary dataset
print("\n1. EXACT DUPLICATES IN PRIMARY DATASET")

primary = frames[0]
duplicates = primary[
    primary.duplicated(
        subset=[
            col for col in primary.columns
            if col not in ["EDUCATION_LEVEL", "SOURCE_FILE"]
        ],
        keep=False
    )
]

print(duplicates.to_string(index=False))

# 2. Repeated French names across all datasets
print("\n2. REPEATED SCHOOL NAMES")

repeated = all_schools[
    all_schools.duplicated(
        subset=["NOM_ETABLISSENTFR"],
        keep=False
    )
].sort_values("NOM_ETABLISSENTFR")

print(
    repeated[
        [
            "NOM_ETABLISSENTFR",
            "PROVINCE",
            "REGION",
            "EDUCATION_LEVEL"
        ]
    ].to_string(index=False)
)

# 3. Provinces associated with multiple regions
print("\n3. PROVINCES ASSOCIATED WITH MULTIPLE REGIONS")

province_regions = (
    all_schools.groupby("PROVINCE")["REGION"]
    .nunique()
)

inconsistent = province_regions[province_regions > 1]

print(inconsistent)

# 4. Exact records appearing across different files
print("\n4. CROSS-DATASET EXACT DUPLICATES")

comparison_columns = [
    "NOM_ETABLISSENTFR",
    "NOM_ETABLISSENTAR",
    "ADRESSEFR",
    "ADRESSEAR",
    "TELEPHONE",
    "PROVINCE",
    "REGION"
]

cross_duplicates = all_schools[
    all_schools.duplicated(
        subset=comparison_columns,
        keep=False
    )
].sort_values("NOM_ETABLISSENTFR")

print(
    cross_duplicates[
        comparison_columns + ["EDUCATION_LEVEL"]
    ].to_string(index=False)
)
