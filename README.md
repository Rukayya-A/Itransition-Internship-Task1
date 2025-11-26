# **Task 1 – Data Ingestion & Transformation**

This task cleans a "not quite" JSON file originally written in **Ruby hash syntax**, converts it into valid JSON, loads it into a SQLite database, and generates an aggregated summary table using SQL within the database.

---

## 📁 **Task Structure**

```
.
├── task1_d.json        # Original faulty file (Ruby hash, not valid JSON)
├── task1.py            # Cleans JSON file and ingests cleaned data into SQLite
├── task1_c.json        # Cleaned JSON file
├── task1.db            # SQLite database generated after ingestion
└── summary_table.sql           # SQL transformation to build summary table
```

---

## **1. Cleaning and Ingestion**

Running this script:
- Converts the Ruby-style syntax and produces a valid JSON file (`task1_c.json`)
- Creates the `books` table   
- Loads all cleaned records into `task1.db`  
- Ensures IDs are unique  

### Run:
```bash
python task1.py
```

After running, the database will contain a fully populated `books` table.

---

## **2. SQL Transformation (Inside the Database)**

`summary_table.sql` generates a summary table with:

- `publication_year`  
- `book_count` published that year  
- `average_price_usd` of books published that year in USD rounded to cents using conversion rate €1 = $1.2.

### Run:
```bash
sqlite3 task1.db < summary_table.sql
```

---

## **Output**

- **books** — ingested data  
- **summary_table** — aggregated counts and USD price averages by publication year  

---