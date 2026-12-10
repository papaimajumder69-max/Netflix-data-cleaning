import pandas as pd

df = pd.read_csv("raw_data.csv")
before_rows = len(df)
nulls_before = df.isnull().sum().to_dict()

df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(r"\s+", "_", regex=True)
)

df = df.drop_duplicates()

for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].astype("string").str.strip()

# Move misplaced duration values out of rating
misplaced = df["rating"].str.contains(r"\bmin\b", case=False, na=False)
misplaced_count = int(misplaced.sum())
df.loc[misplaced & df["duration"].isna(), "duration"] = df.loc[misplaced & df["duration"].isna(), "rating"]
df.loc[misplaced, "rating"] = pd.NA

for col in ["director", "cast", "country"]:
    if col in df.columns:
        df[col] = df[col].fillna("Unknown")

if "date_added" in df.columns:
    dt = pd.to_datetime(df["date_added"], errors="coerce")
    df["date_added"] = dt.dt.strftime("%d-%m-%Y")

if "release_year" in df.columns:
    df["release_year"] = pd.to_numeric(df["release_year"], errors="coerce").astype("Int64")

df.to_csv("cleaned_data.csv", index=False)

print("Rows before:", before_rows, "| after:", len(df))
print("Moved misplaced ratings -> duration:", misplaced_count)
print("Nulls after:", df.isnull().sum().to_dict())
