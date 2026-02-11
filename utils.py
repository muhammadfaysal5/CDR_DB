import pandas as pd

# Standard column mapping to handle inconsistent CDR schemas
COLUMN_MAP = {
    "a_party": ["a_party", "caller", "from", "calling_number", "source"],
    "b_party": ["b_party", "callee", "to", "called_number", "destination"],
    "timestamp": ["timestamp", "time", "date_time", "call_time"],
    "duration": ["duration", "call_duration", "seconds", "call_length"],
    "latitude": ["lat", "latitude"],
    "longitude": ["lon", "longitude", "lng"]
}

def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Normalize column names to a standard investigative schema
    """
    df.columns = df.columns.str.lower().str.strip()

    for standard, variants in COLUMN_MAP.items():
        for variant in variants:
            if variant in df.columns:
                df.rename(columns={variant: standard}, inplace=True)
                break

    return df


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and prepare CDR data for analytics
    """
    df = normalize_columns(df)

    # Convert timestamp safely
    if "timestamp" in df.columns:
        df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")

    # Convert duration safely
    if "duration" in df.columns:
        df["duration"] = pd.to_numeric(df["duration"], errors="coerce")

    # Drop completely empty rows
    df.dropna(how="all", inplace=True)

    return df
