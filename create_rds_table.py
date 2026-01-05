from sqlalchemy import create_engine, text

# Your database details
DB_USER = "postgres"
DB_PASSWORD = "sayeed2026!" 
DB_HOST = "crypto-db.c6lgk8qqkp23.us-east-1.rds.amazonaws.com"
DB_PORT = "5432"
DB_NAME = "postgres"

# Connection string
conn_string = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# THE CRITICAL FIX: We add connect_args to tell AWS we want an encrypted connection
engine = create_engine(
    conn_string, 
    connect_args={'sslmode': 'require'}
)

create_table_query = """
CREATE TABLE IF NOT EXISTS crypto_prices (
    id VARCHAR(50),
    symbol VARCHAR(10),
    current_price DECIMAL,
    market_cap BIGINT,
    total_volume BIGINT,
    extracted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
"""

try:
    print(f"📡 Attempting Secure (SSL) Connection to RDS...")
    with engine.connect() as conn:
        conn.execute(text(create_table_query))
        conn.commit()
    print("🐘 Success! PostgreSQL table 'crypto_prices' is created.")
except Exception as e:
    print(f"❌ Connection failed: {e}")
