from pathlib import Path

def load_parquet(df, output_path):
    """Guarda el DataFrame en Parquet con compresión Snappy."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(output_path, index=False, engine="pyarrow", compression="snappy")
    return output_path
