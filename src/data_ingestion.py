import pandas as pd
import numpy as np
import os

# Ensure the data directory exists in the main project directory
main_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_dir = os.path.join(main_dir, 'data')
os.makedirs(data_dir, exist_ok=True)

df = pd.read_csv('https://raw.githubusercontent.com/araj2/customer-database/master/Ecommerce%20Customers.csv')

df = df.iloc[:, 3:]

df = df[df['Length of Membership'] > 1]

df.drop(columns=['Avg. Session Length'],inplace=True)
# df.to_csv(os.path.join('data','customer.csv'))

df.to_csv(os.path.join(data_dir, 'customer.csv'))