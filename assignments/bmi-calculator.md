# BMI Calculator

## 🎯 Objective

Write a Python program that:

- Asks the user for their **height (in meters)**  
- Asks the user for their **weight (in kilograms)**  
- Calculates the **BMI**
- Prints:
  - The BMI score (rounded to 2 decimal places)
  - The BMI category based on the score

---

## 📌 Formula

$$
BMI = \frac{weight}{height^2}
$$

---

## 📊 BMI Categories

  - Less than 18.5 → Underweight  
  - 18.5 – 24.9 → Normal weight  
  - 25 – 29.9 → Overweight  
  - 30 or more → Obese  

---

  ## 🖥 Sample Output

  ```
  Your BMI is 22.86
  Category: Normal weight
  ```

---

## ⚠️ Edge Case

  - What happens if the user enters `0` as height?
  - Why does this cause an error?
  - How can you modify your program to avoid this error?

---

## 📝 Instructions

  - Round the BMI value to 2 decimal places.
  - Handle invalid input such as height equal to 0.