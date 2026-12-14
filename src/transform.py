import pandas as pd

def transform_data(df):
    """Normaliza columnas, elimina duplicados y trata nulos."""
    df = df.copy()
    df.columns = (df.columns.str.strip().str.lower()
                  .str.replace(r"[^a-z0-9]+", "_", regex=True)
                  .str.strip("_"))
    df = df.drop_duplicates()

    df["cantidad"] = pd.to_numeric(df["cantidad"], errors="coerce")
    df["precio_unitario"] = pd.to_numeric(df["precio_unitario"], errors="coerce")
    df["fecha"] = pd.to_datetime(df["fecha"], errors="coerce")

    # Campos esenciales: se eliminan filas incompletas, no se inventan datos.
    df = df.dropna(subset=["id_venta","fecha","producto",
                           "cantidad","precio_unitario"])

    # Región es descriptiva, por eso se imputa con una categoría explícita.
    df["producto"] = df["producto"].astype("string").str.strip().str.title()
    df["region"] = df["region"].astype("string").str.strip().str.upper()
    df["region"] = df["region"].fillna("SIN_DATO")
    df.loc[df["region"].eq(""), "region"] = "SIN_DATO"

    df = df[(df["cantidad"] > 0) & (df["precio_unitario"] >= 0)]
    df["total_venta"] = df["cantidad"] * df["precio_unitario"]
    return df.reset_index(drop=True)
