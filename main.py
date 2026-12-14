from pathlib import Path
from src.extract import extract_data
from src.transform import transform_data
from src.load import load_parquet

BASE_DIR = Path(__file__).resolve().parent

def main():
    print("Iniciando pipeline ETL...")
    raw = extract_data(BASE_DIR / "data" / "ventas_ejemplo.csv")
    print(f"Registros extraídos: {len(raw)}")
    clean = transform_data(raw)
    print(f"Registros luego de limpieza: {len(clean)}")
    result = load_parquet(clean, BASE_DIR / "output" / "ventas_limpias.parquet")
    print(f"Archivo generado: {result}")
    print(f"Ventas totales: ${clean['total_venta'].sum():,.2f}")

if __name__ == "__main__":
    main()
