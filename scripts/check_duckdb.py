import os
import duckdb

print("🔍 Starting DuckDB check...")

db_path = os.path.join("..", "output", "temperature_analysis.duckdb")

print(f"📂 Looking for database at: {db_path}")

if not os.path.exists(db_path):
    print("❌ Database file not found. Check your ETL output folder path.")
else:
    print("✅ Database file found! Connecting...")
    con = duckdb.connect(db_path)
    print("✅ Connected to DuckDB!")

    print("\n📋 Tables in database:")
    print(con.execute("SHOW TABLES").fetchdf())

    print("\n🧠 First few rows from table:")
    print(con.execute("SELECT * FROM temperature_summary LIMIT 5").fetchdf())


    con.close()
    print("✅ Connection closed.")
