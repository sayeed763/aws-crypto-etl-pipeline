import requests
import pandas as pd
from datetime import datetime

def fetch_crypto_data():
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {
        'vs_currency': 'usd',
        'ids': 'bitcoin,ethereum,cardano,solana',
        'order': 'market_cap_desc'
    }
    
    response = requests.get(url, params=params)
    data = response.json()
    
    df = pd.DataFrame(data)
    # Keep only the important columns
    df = df[['id', 'symbol', 'current_price', 'market_cap', 'total_volume', 'last_updated']]
    df['extracted_at'] = datetime.now()
    
    print("🚀 Extracted Data:")
    print(df.head())
    
    # Save a local copy for the 'Bronze' layer
    df.to_json("raw_crypto_data.json", orient='records')
    print("\n✅ Saved raw JSON locally.")

if __name__ == "__main__":
    fetch_crypto_data()
