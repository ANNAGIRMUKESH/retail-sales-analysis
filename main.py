import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("data/retail_sales_dataset.csv")
print(df.head(5))
print(df.shape)
print(df.info())
description = df.describe()
null_counts = df.isnull().sum()
duplicated_count = df.duplicated().sum()
print(f"Null counts:\n{null_counts}")
print(f"Duplicated count: {duplicated_count}")
#Use Pandas to_datetime() function.
df['Date'] = pd.to_datetime(df['Date'])
df.info()
df['month_name'] = df['Date'].dt.month_name()
print(df[['Date', 'month_name']].head(10))
month_order = [
    'January', 'February', 'March',
    'April', 'May', 'June',
    'July', 'August', 'September',
    'October', 'November', 'December'
]
sum_month = df.groupby('month_name')['Total Amount'].sum()
sum_month = sum_month.reindex(month_order)
print(sum_month)
highsum_month = sum_month.sort_values(ascending=False)
print(highsum_month)
total_sales = df['Total Amount'].sum()
print("total sales:", total_sales)
average_transaction = df['Total Amount'].mean()
print("average transaction:", average_transaction)

#Let's find which product category generates the highest revenue.
category_revenue = df.groupby('Product Category')['Total Amount'].sum()
print(category_revenue)
#Let's find out how many unique customers purchased from this retail business.
unique_customers = df['Customer ID'].nunique()
print("unique customers:", unique_customers)
#Let's understand how much revenue comes from each gender.
gender_revenue = df.groupby('Gender')['Total Amount'].sum()
print(gender_revenue)
#Let's understand which age group contributes the most revenue.
df['age_group_revenue'] = df['Age'].apply(lambda x: 'young' if x < 25 else 'adult' if x <= 40 else 'senior')
print(df[['Age','age_group_revenue']].head(5))
#Now let's find which age group generates the highest revenue.
age_group_revenue = df.groupby('age_group_revenue')['Total Amount'].sum()
print(age_group_revenue)
#Find the highest-spending age group
highest_spending_age_group = age_group_revenue.idxmax()
print("highest spending age group:", highest_spending_age_group)
#Find the lowest-spending age group.
lowest_spending_age_group = age_group_revenue.idxmin()
print("lowest spending age group:", lowest_spending_age_group)
#Let's find which product category sold the highest total quantity.
high_product_sales = df.groupby('Product Category')['Quantity'].sum().sort_values(ascending=False)
print(high_product_sales)
#Find the most popular product category.
most_popular_product_category = high_product_sales.idxmax()
print("most popular product category:", most_popular_product_category)
#Find the average Price per Unit for each Product Category.
average_price_per_unit =df.groupby('Product Category')['Price per Unit'].mean()
print(average_price_per_unit)
#Task: Create a bar chart showing monthly sales revenue.
plt.figure(figsize=(10,6))
bars = plt.bar(sum_month.index, sum_month.values)
plt.bar_label(bars, fmt='{:,.0f}')
plt.title( "Monthly Sales Revenue")
plt.xlabel('month')
plt.ylabel('total sales revenue ')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/monthly_sales_revenue.png")

#Your next task: Replace your existing plt.bar_label(bars) with the formatted version and run it.




plt.figure(figsize=(8, 5))
bars = plt.bar(category_revenue.index,category_revenue.values)
plt.bar_label(bars,fmt='{:,.0f}')
plt.title('Revenue by Product Category')
plt.xlabel('Product Category')
plt.ylabel('Revenue')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/category_revenue.png")


plt.figure(figsize=(8,5))
bars = plt.bar(gender_revenue.index,gender_revenue.values)
plt.bar_label(bars,fmt='{:,.0f}')
plt.title('Revenue By Gender')
plt.xlabel('Gender')
plt.ylabel('Revenue')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/gender_revenue.png")


#Task: Find the top 5 transactions by revenue.
high_transactions = df['Total Amount'].sort_values(ascending=False).head(5)
print(high_transactions)

high_amount = df[['Transaction ID',	'Customer ID',	'Product Category',	'Quantity'	,'Total Amount']].sort_values('Total Amount',ascending=False).head(5)
print(high_amount)
customers_total_spending = df.groupby('Customer ID')[ 'Total Amount'].sum()
print(customers_total_spending)
high_customers_spending = customers_total_spending.sort_values(ascending=False).head(5)
print(high_customers_spending)
product_category = df.groupby('Product Category')['Quantity'].sum().sort_values(ascending =False).head(5)
print(product_category)
high_quntity_sold = product_category.idxmax()
print(high_quntity_sold)
