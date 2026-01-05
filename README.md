# 🚀 AWS Crypto ETL Pipeline

An automated data engineering pipeline that extracts live cryptocurrency market data, transforms it using Python, and loads it into a multi-tier cloud architecture (AWS S3 & RDS).



## 🏗️ Architecture
This project follows the **Medallion Architecture** pattern:
* **Bronze Layer (Raw):** Live data extracted from the CoinGecko API and stored as JSON in **AWS S3** for archival.
* **Silver Layer (Cleaned):** Data processed via **Pandas** to handle type casting, rounding, and investment tier categorization.
* **Gold Layer (Database):** Structured data loaded into an **AWS RDS (PostgreSQL)** instance for production use and BI reporting.

## 🛠️ Tech Stack
* **Language:** Python 3.10+
* **Libraries:** Pandas, SQLAlchemy, Requests, Psycopg2
* **Cloud Infrastructure:**
    * **AWS S3:** Scalable object storage for the Data Lake.
    * **AWS RDS:** Managed PostgreSQL database for the relational warehouse.
    * **AWS IAM:** Secure access management.

## 📂 Project Structure
* `extract_crypto.py`: Interface with CoinGecko API to fetch real-time prices.
* `silver_layer_clean.py`: Transformation logic (cleaning and tiering).
* `upload_crypto_to_s3.py`: Logic to backup raw data to the S3 Data Lake.
* `create_rds_table.py`: DDL script to initialize the PostgreSQL schema.
* `load_to_rds.py`: Final ingestion script utilizing **SSL encryption** for secure cloud transmission.

## 📊 Sample Data Output
After processing, the data in the **PostgreSQL** table looks like this:

| id | symbol | current_price | market_cap | investment_tier |
| :--- | :--- | :--- | :--- | :--- |
| bitcoin | btc | 92512.00 | 1847624767139 | **High** |
| ethereum | eth | 3162.69 | 381719665877 | **High** |
| solana | sol | 135.11 | 76121255046 | **Medium** |
| cardano | ada | 0.40 | 14554211860 | **Low** |

## 🔑 Key Challenges Overcome
* **Network Security:** Configured AWS Security Groups and VPC Inbound Rules to allow secure remote database access on port 5432.
* **Encryption:** Implemented `sslmode: require` in SQLAlchemy to meet AWS RDS security standards for remote connections.
* **Authentication:** Managed PostgreSQL user permissions and URL-encoding for robust database handshakes.

---
*Created by Mohamad Sayeeduddin - Data Engineering Portfolio 2026*
