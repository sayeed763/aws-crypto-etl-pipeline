import pandas as pd
from sqlalchemy import create_engine

# Database details
DB_USER = "postgres"
DB_PASSWORD = "SayeedProject2026" # The new, clean password
DB_HOST = "crypto-db.c6lgk8qqkp23.us-east-1.rds.amazonaws.com"
DB_PORT = "5432"
DB_NAME = "postgres"

def load_data():
    try:
        # 1. Read the silver data
        df = pd.read_csv("crypto_silver_cleaned.csv")
        
        # 2. Connection string
        conn_string = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
        
        # 3. Create engine with SSL
        engine = create_engine(conn_string, connect_args={'sslmode': 'require'})
        
        print(f"🚀 Pushing {len(df)} rows to AWS RDS...")
        
        # 4. Load into table
        df.to_sql('crypto_prices', engine, if_exists='append', index=False)
        
        print("✅ SUCCESS! Project #2 is officially live in the cloud.")
        
    except Exception as e:
        print(f"❌ Load failed: {e}")

if __name__ == "__main__":
    load_data()
