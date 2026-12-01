import pandas as pd 

#Exercise 1: Inspect the Data

df = pd.read_csv("data/messy_sales.csv")

df.info()
print(df.isnull().sum())

#Exercise 1 Observations
#1. The Order ID has 31 missing values so some orders have no identifier
#2. Unit price has dtype str but it should be a float for the calculations.
#3. Quantity sold has 94 missing values which is almsot 2% of the rows.

#Exercise 2: Standard column names
df.columns = df.columns.str.lower().str.replace(" ","_")
print(df.columns.tolist())