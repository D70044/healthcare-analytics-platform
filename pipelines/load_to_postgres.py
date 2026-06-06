import pandas as pd
from sqlalchemy import create_engine
from getpass import getpass
from urllib.parse import quote_plus

DB_USER = "postgres"
DB_PASSWORD = quote_plus(getpass("Enter PostgreSQL password: "))
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "healthcare_analytics"

engine = create_engine(
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

tables = {
    "patients": "Data/Raw/patients.csv",
    "hospitals": "Data/Raw/hospitals.csv",
    "doctors": "Data/Raw/doctors.csv",
    "appointments": "Data/Raw/appointments.csv",
    "treatments": "Data/Raw/treatments.csv"
}

for table, file in tables.items():
    df = pd.read_csv(file)
    df.to_sql(table, engine, if_exists="append", index=False)
    print(f"{table} loaded successfully")

print("All healthcare data loaded successfully")