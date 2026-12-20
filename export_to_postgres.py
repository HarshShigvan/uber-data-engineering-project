from sqlalchemy import create_engine
import pandas as pd

if 'data_exporter' not in globals():
    from mage_ai.data_preparation.decorators import data_exporter


@data_exporter
def export_data(data, *args, **kwargs):
    # PostgreSQL connection details (YOUR_PASSWORD chya jagi tujha password tak)
    user = "postgres"
    password = "YOUR_PASSWORD"
    host = "localhost"
    port = "5432"
    database = "uber_data_db"

    engine = create_engine(f"postgresql://{user}:{password}@{host}:{port}/{database}")

    for table_name, table_df in data.items():
        if isinstance(table_df, pd.DataFrame):
            table_df.to_sql(name=table_name, con=engine, if_exists="replace", index=False)
            print(f"Loaded table: {table_name} ({len(table_df)} rows)")