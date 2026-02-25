# Electricity Bill

## 🎯 Objective

Write a Python program that:

- Asks the user for the **customer name**  
- Asks the user for the **number of units consumed**  
- Calculates the **electricity bill** based on slab rates
- Adds a fixed charge of ₹75 for everyone
- Applies a 5% discount if the final bill exceeds ₹1000
- Prints:
  - Customer name
  - Total bill amount (rounded to two decimal points)

---

## 📊 Slab rates

  - First 100 units → ₹1.5 per unit
  - Next 100 units (101–200) → ₹2.5 per unit
  - Next 100 units (201–300) → ₹4.0 per unit
  - Above 300 units → ₹6.0 per unit

---

## 🖥 Sample Outputs

### Sample 1
```
Customer: Ayesha
Units: 275

Total bill: ₹775.00
```

### Sample 2
```
Customer: Bhavesh
Units: 0

Total bill: ₹75.00
```

### Sample 3
```
Customer: Candice
Units: 350

Total bill: ₹1116.25
```

### Sample 4
```
Customer: Daniel
Units: -70

Invalid input! 
```

### Sample 5
```
Customer: Eve
Units: 500

Total bill: ₹1900.00
```

---

## ⚠️ Edge Case

  - What happens if the user enters `0` or negative units? (see sample outputs)
  - What if user enters text instead of numbers?

---

## 📝 Instructions

  - Round the final bill to 2 decimal places.
  - Handle invalid input such as negative units.
  - Keep your logic clean and readable. Add comments where appropriate. 