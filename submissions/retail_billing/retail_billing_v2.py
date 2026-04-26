import pandas as pd
import csv
import logging
logging.basicConfig(filename = 'error.log', level = logging.ERROR, 
                    format='%(asctime)s - %(funcName)s - %(message)s')

def read_store():
    #read the csv transaction file
    file_path = r"C:\Users\Tanvi\Documents\python_prac_ferd\retail_billing\retail_stores.csv"
    stores = pd.read_csv(file_path)
    return stores
    #stores = stores.set_index('store_id')
    #print(stores.dtypes)

#validates data
def is_negative(txn):
    return int(txn['quantity']) < 0 or int(txn['price']) < 0

def is_product_category_missing(txn):
    return txn['product'] == "" or txn['category'] == ""

#cleans data
def trim_productname(txn):
    return txn['product'].strip()

#normalize product name
def normalise_productname(txn):
    return txn['product'].capitalize()

def convert_list_to_df(final_list):
	processed_customers = pd.DataFrame(final_list)
	return processed_customers

def processing_loop(reader):
    txn_record = set()
    i = 0
    final_list = []
    counter_product_detail_missing = 0
    counter_negative_qty_price = 0
    counter_duplicate_record = 0

    for record in reader:
        i +=1
        #print(record)

        if is_product_category_missing(record):
            #write in txt file and count
            counter_product_detail_missing +=1
          #  logging.error("product/category missing in ", {record['transaction_id']})
            logging.error("product/category missing in ")
            print("product/category missing")
            continue
        
        if is_negative(record):
            counter_negative_qty_price += 1
           # logging.error("qty/price negative in ", {record['transaction_id']})
            logging.error("qty/price negative in ")
            print("qty/price negative")
            continue

        record['product'] = trim_productname(record)
        record['product'] = normalise_productname(record)
        
        concat_key = (record['transaction_id'] + record['store_id'] + record['product'] + record['date'])
        if concat_key in txn_record:
            counter_duplicate_record += 1
            #logging.error("Duplicate record", {concat_key})
            logging.error("Duplicate record")
            continue

        txn_record.add(concat_key)
        #print("txn_record: ", txn_record)
        

        final_list.append(record)
    print('Total records attempted to process: ', i)
    print('-'*20)

    print('counter_product_detail_missing: ', counter_product_detail_missing)
    print('-'*20)

    print('counter_negative_qty_price: ', counter_negative_qty_price)
    print('-'*20)

    print('counter_duplicate_record: ', counter_duplicate_record)
    print('-'*20)

    print('Total valid records: ', len(final_list))
    print('-'*20)


    final_df = convert_list_to_df(final_list)
    final_df['price'] = final_df['price'].astype(int)
    final_df['quantity'] = final_df['quantity'].astype(int)
    #print(final_df.dtypes)
    return final_df

#read df
def read_input():
    with open('retail_txn_sample.csv') as txn_file:
        reader = csv.DictReader(txn_file)
        final = processing_loop(reader)
        return final
"""
final = read_input()
print(final)
print('-'*20)

#generate analytics report
#Revenues of each store
Revenue_by_store = final[['store_id', 'price']]
print(Revenue_by_store)

print('Data type of Revenue_by_store: ', Revenue_by_store.dtypes)
Revenue_by_store = Revenue_by_store.groupby('store_id').sum()
print('Data type of Revenue_by_store: ', Revenue_by_store.dtypes)
#throws error
#Revenue_by_store = Revenue_by_store.join(stores, on = 'store_id')
print(Revenue_by_store)
print('-'*20)

#Revenues per category
Revenue_by_category = final[['category', 'price']]
Revenue_by_category = Revenue_by_category.groupby(['category']).sum()
print(Revenue_by_category)
print('-'*20)

#Revenues per day
Revenue_by_date = final[['date', 'price']]
Revenue_by_date = Revenue_by_date.groupby(['date']).sum()
print(Revenue_by_date)
print('-'*20)

#Top 2 products by revenue
Revenue_by_product = final[['product', 'price']]
Revenue_by_product = Revenue_by_product.groupby(['product']).sum().sort_values(by='price',ascending = False).head(2)
print(Revenue_by_product)
print('-'*20)

#Top 2 products by qty
Qty_by_product = final[['product', 'quantity']]
Qty_by_product = Qty_by_product.groupby(['product']).sum().sort_values(by='quantity',ascending = False).head(2)
print(Qty_by_product)
print('-'*20)

#Number of unique customers per product
Customer_by_product = final[['product', 'customer_id']].groupby('product').nunique()
#Customer_by_product = Customer_by_product.unique(Customer_by_product['customer_id'])
print(Customer_by_product)
print('-'*20)

#Total spend of customer
#Customer_report = final[['customer_id', 'price', 'transaction_id', 'product']].groupby('customer_id').sum('price').nunique()
Customer_report = final[['customer_id', 'transaction_id', 'product']].groupby('customer_id').nunique()
print(Customer_report)
"""
"""
implement writing error logs ---done
main functin separate 
same df to read and process with comments column --- let it be dict for now
"""