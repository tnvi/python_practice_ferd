import retail_billing_v2 as r2
import report_logic as rl
"""
def main():
    print(rl.Revenue_by_store)
    print('-'*40)
    print(rl.Revenue_by_category)
    print('-'*40)
    print(rl.Revenue_by_date)
    print('-'*40)
    print(rl.Revenue_by_product)
    print('-'*40)
    print(rl.Qty_by_product)
    print('-'*40)
    print(rl.Customer_by_product)
    print('-'*40)
    print(rl.Customer_report)
"""

def main():
    final = r2.read_input()
    rl.generate_report(final)

if __name__ == "__main__":
    main()
