# Batch Billing

## 🎯 Objective

Write a Python program that batch processes customer bills.
A list of customers (name and units) will be given. 
The program should:

- Calculate the **electricity bill** of each customer based on provided billing logic. 
- Handle processing flow based on rules provided. 
- Output a small summary report at the end.

---

## 🧮 Billing Logic

- Calculate the bill based on slab rates provided
- Add a fixed charge of ₹75 for everyone
- Apply a 5% discount if the final bill exceeds ₹1000

---

## 📊 Slab rates

  - First 50 units → ₹1.5 per unit
  - Next 100 units (51–150) → ₹2.5 per unit
  - Next 200 units (151–350) → ₹4.0 per unit
  - Above 350 units → ₹6.0 per unit

---

## 📦 Input Data

Use the following list in your code. 

```
customers = [
    {"name": "Ayesha", "units": 275},
    {"name": "Bhavesh", "units": 0},
    {"name": "Candice", "units": 450},
    {"name": "Daniel", "units": -70},
    {"name": "Eve", "units": 600},
    {"name": "STOP", "units": 120},
    {"name": "Frank", "units": 150}
]

```

---

## 📋 Rules
1. If name is STOP, stop processing the entire batch 
2. If units is invalid (negative value), skip processing for that customer
3. Otherwise, calculate the bill as per billing logic. 

---

## 📤 Output Requirements

For each processed customer, print:
- Customer name
- Units
- Final bill (₹, rounded to 2 decimals)

At the end, print a summary report:
- Total customers processed (valid only)
- Invalid customers count
- Total revenue (sum of bills)
- Highest bill customer (name + bill)

---

## 🖥 Sample Output

```
Processed:
- Ayesha (275) -> ₹900.00
- Bhavesh (0) -> ₹75.00
- Candice (450) -> ₹1710.00
- Daniel (-70) -> Invalid input!
- Eve (600) -> ₹2565.00

Stopped processing after Eve due to STOP command.

Summary:
- Total customers processed: 4
- Invalid customers skipped: 1
- Total revenue: ₹5250.00
- Highest bill: Eve (₹2565.00)

```

---

## 🚀 Bonus (Optional)

Track who received a discount and print their names at the end

---

## 📝 Instructions

  - Write in a separate file batch-billing.py
  - Choose the right loop statement. 
  - Keep your logic clean and readable. Add comments where appropriate. 
  - Separate logic into functions wherever appropriate