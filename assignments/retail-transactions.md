# Retail Transaction Logs Processing

## 🎯 Objective

A retail company exports daily transaction logs from multiple stores.
The exported logs may contain invalid or duplicate records. 

Write a python program that
- Reads the transaction data
- Cleans and validates the data
- Generates analytical reports

---

## 📦 Input Data
Following are sample input files. 

All transaction files are located in:
```
data/
transactions_2026_02_01.csv
transactions_2026_02_02.csv
transactions_2026_02_03.csv
```

Example transaction file:
```
transaction_id,store_id,customer_id,product,category,price,quantity,date
T1001,S001,C001,Laptop,Electronics,70000,1,2026-02-01
T1002,S001,C002,Mouse,Electronics,500,2,2026-02-01
T1003,S002,C001,Keyboard,Electronics,1500,1,2026-02-02
T1004,S002,C003,Coffee Maker,Home,3000,1,2026-02-02
T1002,S001,C002,Mouse,Electronics,500,2,2026-02-01
T1005,S003,C004,Notebook,Stationery,200,5,2026-02-03
T1006,S003,C004,Notebook ,Stationery,200,5,2026-02-03
```

Store metadata can be found at `stores.csv`
```
store_id,store_name,city
S001,Central Mall,Mumbai
S002,Lake View,Pune
S003,City Center,Bangalore
```

---

## 📋 Validations
Records must be discarded in following scenarios
- price or quantity is negative
- missing product or category 

Additionally, perform following cleaning operations. 
- Remove leading/trailing whitespace from product names
- Normalize product names to consistent capitalization
- Remove duplicates (having same transaction id, store id, product, date) 

---

## 📤 Output Requirements
1. Cleaned dataset
2. Transaction report 
   - Total Input Records
   - Invalid Records found 
   - Duplicate Records found
   - Valid Transactions found
   - Revenues of each store
   - Revenues per category
   - Revenues per day
3. Product report 
   - Top 5 products by revenue
   - Top 5 products by quantity sold
   - Number of unique customers per product
4. Customer report 
   - For each customer:
     - total spending
     - number of transactions
     - unique products purchased
5. Suspicious transaction (where `order value > 100000`) should be written to `suspicious_transactions.txt`
6. Invalid records should be written to `invalid_records.txt`

---

## 🖥 Sample Output
1. cleaned_transactions.csv
```
transaction_id,store_id,customer_id,product,category,price,quantity,date,order_value
T1001,S001,C001,Laptop,Electronics,70000,1,2026-02-01,70000
T1002,S001,C002,Mouse,Electronics,500,2,2026-02-01,1000
T1003,S002,C001,Keyboard,Electronics,1500,1,2026-02-02,1500
```

2. sales_summary.txt
```
Retail Analytics Report
-----------------------

Total Raw Records: 7
Invalid Records Removed: 0
Duplicate Records Removed: 1
Valid Transactions: 6

Revenue by Store
S001 Central Mall: 71000
S002 Lake View: 4500
S003 City Center: 2000

Revenue by Category
Electronics: 72000
Home: 3000
Stationery: 1000

Daily revenue
2026-02-01: 71000
2026-02-02: 4500
2026-02-03: 1000
```

3. product_report.txt
```
Top Products by Revenue
Laptop: 70000
Keyboard: 1500
Mouse: 1000

Top Products by Quantity
Notebook: 10
Mouse: 2
Keyboard: 1

Unique Customers per Product
Laptop: 1
Mouse: 1
Keyboard: 1
Notebook: 1
```

4. customer_report.txt
```
C001
  Total Spent: 71500
  Transactions: 2
  Products: Laptop, Keyboard
```

---

## 📝 Instructions

- Write in a separate file retail-analytics.py
- Choose the right data structure for optimal solution.
- Keep your logic clean and readable. Add comments where appropriate.
- Separate logic into functions wherever appropriate. 
- Design your solution so that it can scale 100k+ transaction records. 