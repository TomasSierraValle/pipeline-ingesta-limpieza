from pathlib import Path
import pandas as pd

def extract_data(file_path):
    """Lee el CSV usando tipos adecuados para optimizar memoria."""
    file_path = Path(file_path)
    if not file_path.exists():
        raise FileNotFoundError(f"No se encontró: {file_path}")
    return pd.read_csv(
        file_path,
        dtype={"id_venta":"string","id_cliente":"string",
               "producto":"category","region":"category"},
        parse_dates=["fecha"],
        low_memory=False
    )
