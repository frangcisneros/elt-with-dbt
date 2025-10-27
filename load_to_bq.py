import pandas as pd
from pandas_gbq import to_gbq
import os

# --- Configuración ---
PROJECT_ID = "elt-with-dbt-476220"
DATASET_ID = "olist_raw"
DATA_FOLDER = "./dataset"  # Carpeta donde están tus CSVs


def load_csv_to_bigquery(csv_file_path, table_id):
    """Carga un archivo CSV a una tabla de BigQuery."""
    try:
        df = pd.read_csv(csv_file_path)

        # Limpia nombres de columnas (BigQuery prefiere sin espacios ni caracteres raros)
        df.columns = df.columns.str.replace(r"[^a-zA-Z0-9_]", "", regex=True)
        # Use dataset.table as destination and pass project_id separately
        full_table_id = f"{DATASET_ID}.{table_id}"

        print(f"Cargando {csv_file_path} en {PROJECT_ID}.{full_table_id}...")
        to_gbq(
            df, full_table_id, project_id=PROJECT_ID, if_exists="replace"
        )  # 'replace' borra y crea la tabla. Usa 'fail' o 'append' si prefieres.

        print(f"¡Éxito! {len(df)} filas cargadas.")
        print(f"¡Éxito! {len(df)} filas cargadas.")

    except Exception as e:
        print(f"Error cargando {csv_file_path}: {e}")


# --- Ejecución ---
if __name__ == "__main__":
    files = [
        "olist_customers_dataset.csv",
        "olist_geolocation_dataset.csv",
        "olist_order_items_dataset.csv",
        "olist_order_payments_dataset.csv",
        "olist_order_reviews_dataset.csv",
        "olist_orders_dataset.csv",
        "olist_products_dataset.csv",
        "olist_sellers_dataset.csv",
        "product_category_name_translation.csv",
    ]

    for file_name in files:
        file_path = os.path.join(DATA_FOLDER, file_name)

        # Crea un nombre de tabla lógico (ej: 'olist_customers_dataset.csv' -> 'customers')
        table_name = (
            file_name.replace("olist_", "")
            .replace("_dataset.csv", "")
            .replace(".csv", "")
        )

        if os.path.exists(file_path):
            load_csv_to_bigquery(file_path, table_name)
        else:
            print(f"Archivo no encontrado: {file_path}")
