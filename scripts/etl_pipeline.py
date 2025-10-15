import pandas as pd
import duckdb
import logging
from rich.logging import RichHandler
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[RichHandler()]
)

DATA_PATH = "../data/GlobalLandTemperaturesByCountry.csv"
DB_PATH = "../output/temperature_analysis.duckdb"

def main():
    logging.info("🚀 Starting ETL process...")

    # 1. Extract
    df = pd.read_csv(DATA_PATH)
    logging.info(f"Loaded dataset with {len(df)} rows.")

    # 2. Transform
    df = df.dropna(subset=["AverageTemperature", "Country"])
    df["dt"] = pd.to_datetime(df["dt"], errors="coerce")
    df["year"] = df["dt"].dt.year
    df_agg = df.groupby(["Country", "year"])["AverageTemperature"].mean().reset_index()
    df_agg.rename(columns={"AverageTemperature": "avg_temp"}, inplace=True)

    logging.info(f"Transformed data has {len(df_agg)} grouped records.")

    # 3. Load
    con = duckdb.connect(DB_PATH)
    con.execute("CREATE OR REPLACE TABLE temperature_summary AS SELECT * FROM df_agg")
    con.close()

    logging.info(f"✅ Data loaded into DuckDB at: {DB_PATH}")
    logging.info("🎯 ETL process completed successfully!")

if __name__ == "__main__":
    main()
