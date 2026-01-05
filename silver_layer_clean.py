import pandas as pd
import json

def clean_crypto_data():
    print("🧹 Starting Silver Layer transformation...")
    
    # Load the raw JSON
    with open('raw_crypto_data.json', 'r') as f:
        data = json.load(f)
    
    df = pd.DataFrame(data)
    
    # Transformation 1: Convert current_price to 2 decimal places
    df['current_price'] = df['current_price'].round(2)
    
    # Transformation 2: Add a 'status' column based on price (example logic)
    df['investment_tier'] = df['current_price'].apply(
        lambda x: 'High' if x > 1000 else ('Medium' if x > 10 else 'Low')
    )
    
    # Transformation 3: Rename columns to be more SQL-friendly
    df = df.rename(columns={
        'total_volume': 'daily_volume',
        'market_cap': 'mkt_cap'
    })

    print("✅ Transformation complete. Preview:")
    print(df[['symbol', 'current_price', 'investment_tier']].head())
    
    # Save the cleaned version
    df.to_csv("crypto_silver_cleaned.csv", index=False)
    print("💾 Cleaned data saved as crypto_silver_cleaned.csv")

if __name__ == "__main__":
    clean_crypto_data()
