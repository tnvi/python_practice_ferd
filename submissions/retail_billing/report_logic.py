#import main as m
#import retail_billing_v2 as r2


def generate_report(final):
    #generate analytics report
    #Revenues of each store
    Revenue_by_store = final[['store_id', 'price']]
    print(Revenue_by_store)

    #print('Data type of Revenue_by_store: ', Revenue_by_store.dtypes)
    Revenue_by_store = Revenue_by_store.groupby('store_id').sum()
    #print('Data type of Revenue_by_store: ', Revenue_by_store.dtypes)
    #throws error
    #Revenue_by_store = Revenue_by_store.join(r2.stores, on = 'store_id')
    print(Revenue_by_store)
    print('-'*20)

    #Revenues per category
    Revenue_by_category = final[['category', 'price']]
    Revenue_by_category = Revenue_by_category.groupby(['category']).sum()
    print('Revenue_by_category')
    print(Revenue_by_category)
    print('-'*20)

    #Revenues per day
    Revenue_by_date = final[['date', 'price']]
    Revenue_by_date = Revenue_by_date.groupby(['date']).sum()
    print('Revenue_by_date')
    print(Revenue_by_date)
    print('-'*20)

    #Top 2 products by revenue
    Revenue_by_product = final[['product', 'price']]
    print(Revenue_by_product.dtypes)
    Revenue_by_product = Revenue_by_product.groupby(['product']).sum().sort_values(by='price',ascending = False).head(2)
    print('Revenue_by_product')
    print(Revenue_by_product)
    print('-'*20)

    #Top 2 products by qty
    Qty_by_product = final[['product', 'quantity']]
    print(Qty_by_product.dtypes)
    Qty_by_product = Qty_by_product.groupby(['product']).sum().sort_values(by='quantity',ascending = False).head(2)
    print('Qty_by_product')
    print(Qty_by_product)
    print('-'*20)

    #Number of unique customers per product
    Customer_by_product = final[['product', 'customer_id']].groupby('product').nunique()
    #Customer_by_product = Customer_by_product.unique(Customer_by_product['customer_id'])
    print('Customer_by_product')
    print(Customer_by_product)
    print('-'*20)

    #Total spend of customer
    #Customer_report = final[['customer_id', 'price', 'transaction_id', 'product']].groupby('customer_id').sum('price').nunique()
    Customer_report = final[['customer_id', 'transaction_id', 'product']].groupby('customer_id').nunique()
    print('Customer_report')
    print(Customer_report)
